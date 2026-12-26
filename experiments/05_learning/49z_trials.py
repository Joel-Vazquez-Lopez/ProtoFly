"""Paired movement-configured Brian2 trials. See docs/49z-context.md."""
import argparse
from importlib import import_module
from pathlib import Path

import numpy as np

OD = ("DM1", "DM4")
SEEDS = tuple(range(49901, 49913))
RESULTS = Path("results")


TRANSFER_SEEDS = tuple(range(490101, 490107))


def run(block, total, case, skip=(), transfer=False, downstream=False, cut=False, active=False, mixed=False, bank=None, replication=False):
    if replication:
        assert bank
    if bank:
        assert downstream and not any((transfer, cut, active, mixed))
    if mixed:
        assert downstream and not cut and not active
    if active:
        assert downstream and not cut
    assert not cut or downstream
    assert not (transfer and downstream)
    tag = "49zc" if downstream else "49za" if transfer else "49z"
    if cut:
        assert case == "local_DM1,local_DM4"
        tag = "49ze"
    if active:
        tag = "49zh"
    if mixed:
        tag = "49zk"
    if bank:
        tag = ("49zq_" if replication else "49zl_")+bank
    intensity = .5 if transfer or mixed or bank == "far" else 1.
    from brian2 import Hz, ms, seed

    brain = import_module("49l_replay")
    mix = import_module("49r_mixture")
    motor, pg, common_sides = mix.lateral.prepare(brain, mix.add_common)
    roots = np.array(sorted(brain.index))
    kc, targets = brain.kc, brain.mb_pam
    np.testing.assert_array_equal(kc, np.load(RESULTS / "exp49l_49103.npz")["kc"])
    np.testing.assert_array_equal(targets, np.load(RESULTS / "exp49j.npz")["sources"])
    sides = {o: brain.ann.set_index("root_id").side.reindex(roots[brain.glom[o]]).to_numpy()
             for o in OD}
    if cut:
        choice = import_module("49ze_edge").choice()
        source_root = int(choice.path.split(" / ")[0])
        edge = np.flatnonzero((brain.circ.pre_root_id.to_numpy() == source_root) &
                              (brain.circ.post_root_id.to_numpy() == choice.root))
        assert len(edge) == 1 and brain.synapses.w_[edge[0]] != 0
        print("Cut after prefix", source_root, choice.root, edge, flush=True)
    # The simulator owns the compiled connections. Release the raw frames.
    import gc
    del brain.nd, brain.cd, brain.circ, brain.pre_t, brain.post_t, brain.ann
    gc.collect()
    brain.net.store("start")
    conditions = case.split(",")
    tracked = np.array([], dtype=int)
    if downstream:
        import csv
        with open("docs/49zc-candidates.csv") as handle:
            rows = list(csv.DictReader(handle))
        tracked = np.array([int(r["index"]) for r in rows])
        np.testing.assert_array_equal(roots[tracked], [int(r["root"]) for r in rows])
    if (transfer or downstream) and not cut:
        assert conditions[0] == "baseline"
    else:
        assert len(conditions) == 1 or "baseline" not in conditions
    policies = {name: import_module("49z_policy").prepare(brain, name)
                for name in conditions if name != "baseline"}

    def simulate(sd, o, j, check=False, policy=None):
        odour = OD[o]
        source = ("left", "right")[j]
        brain.net.restore("start")
        seed(sd)
        brain.pgs[odour].rates = np.where(sides[odour] == source, 100, 20) * intensity * Hz
        pg.rates = np.where(common_sides == source, 50, 10) * intensity * Hz
        if policy is not None:
            policy.before()
        brain.net.run(300 * ms)
        times = np.asarray(brain.mon.t / ms)
        prefix = np.bincount(np.asarray(brain.mon.i)[times >= 100], minlength=len(roots))[kc]
        if policy is not None:
            policy.after(prefix, sd, o, j, "49zc" if cut else tag)
        if cut:
            assert brain.synapses.w_[edge[0]] != 0
            brain.synapses.w_[edge] = 0
            assert brain.synapses.w_[edge[0]] == 0
        brain.net.run(700 * ms)
        times = np.asarray(brain.mon.t / ms)
        cells = np.asarray(brain.mon.i)
        full = np.bincount(cells[times >= 100], minlength=len(roots))
        windows = np.stack([np.histogram(times[cells == cell], np.arange(100, 1001, 50))[0]
                            for cell in motor])
        np.testing.assert_array_equal(windows.sum(axis=-1), full[motor])
        if check:
            ref = np.load(RESULTS / f"exp49w_{odour}.npz")
            np.testing.assert_array_equal(ref["activity"][3, j], full[kc])
            np.testing.assert_array_equal(ref["windows"][3, j], windows)
        if downstream:
            bins = np.stack([np.histogram(times[cells == cell], np.arange(100, 1001, 50))[0]
                             for cell in tracked])
            np.testing.assert_array_equal(bins.sum(-1), full[tracked])
            return full, prefix, windows, bins
        return full, prefix, windows

    if case == "baseline" and not transfer:
        for o in range(2):
            for j in range(2):
                simulate(49804, o, j, check=True)
        print("Reference counts and windows passed", flush=True)
    seeds = range(490201, 490211) if downstream else TRANSFER_SEEDS if transfer else (SEEDS if case == "baseline" else SEEDS[6:])
    if active:
        seeds = import_module("49zh_active").SEEDS
    if mixed:
        seeds = import_module("49zk_mixed").SEEDS
    if bank:
        start = 490501 if bank == "near" else 490601
        if replication:
            start += 200
        seeds = range(start, start+10)
    for sd in seeds[block::total]:
        if sd in skip:
            continue
        for name in conditions:
            path = RESULTS / f"exp{tag}_{name}_{sd}.npz"
            if path.exists():
                continue
            data = [simulate(sd, o, j, policy=policies.get(name)) for j in range(2) for o in range(2)]
            arrays = {key: np.stack(rows).reshape(2, 2, *rows[0].shape).astype(np.int32)
                      for key, rows in zip(("counts", "prefix", "windows", "bins"), zip(*data))}
            if cut:
                arrays["cut_roots"] = np.array([source_root, choice.root])
            temp = path.with_suffix(".tmp.npz")
            np.savez_compressed(temp, **arrays, tracked=tracked, seed=sd, motor=motor, kc=kc, targets=targets)
            temp.replace(path)
            print(name, sd, "saved", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("case")
    parser.add_argument("--block", type=int, default=0)
    parser.add_argument("--total", type=int, default=1)
    parser.add_argument("--skip", nargs="*", type=int, default=[])
    parser.add_argument("--transfer", action="store_true")
    parser.add_argument("--downstream", action="store_true")
    parser.add_argument("--cut", action="store_true")
    parser.add_argument("--active", action="store_true")
    parser.add_argument("--mixed", action="store_true")
    parser.add_argument("--bank", choices=["near", "far"])
    parser.add_argument("--replication", action="store_true")
    args = parser.parse_args()
    assert 0 <= args.block < args.total
    run(args.block, args.total, args.case, args.skip, args.transfer, args.downstream, args.cut, args.active, args.mixed, args.bank, args.replication)
