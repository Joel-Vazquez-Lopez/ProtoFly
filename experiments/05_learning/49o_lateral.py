"""49o. Run from root with PYTHONPATH=src, passing DM1 or DM4, then report."""
import argparse
from importlib import import_module

import numpy as np

controller = import_module("49l_controller").controller
SEEDS = range(49501, 49507)


def prepare(brain, common):
    from brian2 import PoissonGroup, Synapses, Hz, ms
    from protofly.connectome.known_neurons import BOLT_PROTOCEREBRAL_NEURONS

    motor = np.load("results/exp49l_49103.npz")["motor"]
    roots = np.array(sorted(brain.index))
    np.testing.assert_array_equal(roots[motor], [720575940629327659, 720575940604737708,
                                                 720575940640978048, 720575940647228468])
    lesion = (brain.circ.pre_root_id.isin([720575940622161366, 720575940620541099]) &
              brain.circ.post_root_id.isin(roots[motor[2:]])).to_numpy()
    assert lesion.sum() == 4
    brain.synapses.w_[np.flatnonzero(lesion)] = 0
    targets = [brain.index[r] for group in BOLT_PROTOCEREBRAL_NEURONS.values()
               for side in ("left", "right") for r in group[side] if r in brain.index]
    bpn = PoissonGroup(len(targets), rates=50 * Hz)
    links = Synapses(bpn, brain.neurons, model="w : volt", on_pre="v_post += w")
    links.connect(i=np.arange(len(targets)), j=targets)
    links.w = brain.DEFAULT_PARAMS["w_syn"] * 250
    brain.neurons.rfc[targets] = 0 * ms
    brain.net.add(bpn, links)
    brain.walk_pg,brain.walk_links = bpn,links
    if common:
        return (motor, *common(brain))
    return motor, None, None


def run(odour, seeds=SEEDS, common=None, rates=(20, 4), tag="49r"):
    from brian2 import Hz, ms, seed

    brain = import_module("49l_replay")
    roots = np.array(sorted(brain.index))
    motor, pg, common_sides = prepare(brain, common)
    if common:
        reference = np.load("results/exp49l_49103.npz")["kc"]
        np.testing.assert_array_equal(brain.kc, reference)
        activity = np.zeros((len(seeds), 2, len(reference)), dtype=int)
    brain.net.store("movement")
    sides = brain.ann.set_index("root_id").side.reindex(roots[brain.glom[odour]]).to_numpy()
    assert set(sides) == {"left", "right"}
    windows = np.zeros((len(seeds), 2, 4, 18), dtype=int)
    for k, sd in enumerate(seeds):
        for j, source in enumerate(("left", "right")):
            brain.net.restore("movement")
            seed(sd)
            brain.pgs[odour].rates = np.where(sides == source, 100, 20) * Hz
            if common:
                pg.rates = np.where(common_sides == source, *rates) * Hz
            brain.net.run(1000 * ms)
            times = np.asarray(brain.mon.t / ms)
            cells = np.asarray(brain.mon.i)
            if common:
                activity[k, j] = np.bincount(cells[times >= 100], minlength=len(roots))[reference]
            for i, cell in enumerate(motor):
                selected = times[cells == cell]
                windows[k, j, i] = np.histogram(selected, np.arange(100, 1001, 50))[0]
                assert windows[k, j, i].sum() == (selected >= 100).sum()
        print(sd, windows[k].sum(axis=-1).tolist(), flush=True)
    if common:
        np.savez_compressed(f"results/exp{tag}_{odour}.npz", windows=windows,
                            seeds=list(seeds), activity=activity)
    else:
        np.savez_compressed(f"results/exp49o_{odour}.npz", windows=windows, seeds=list(seeds))


def analyse(windows):
    gate, turn = controller(windows, True)
    totals = windows.sum(axis=-1)
    lateral = totals[..., 0] - totals[..., 1]
    walking = gate.mean(axis=(0, 2))
    gated = (gate * turn).mean(axis=(0, 2))
    wins = (lateral[:, 0] > lateral[:, 1]).sum()
    left, right = lateral.mean(axis=0)
    passed = ((walking >= .5).all() and left > 0 and right < 0 and wins >= 5
              and gated[0] >= .05 and gated[1] <= -.05)
    return totals, lateral, walking, gated, wins, passed


def report(odour, windows):
    totals, lateral, walking, gated, wins, passed = analyse(windows)
    for j, side in enumerate(("L", "R")):
        means = " | ".join(f"{n:.2f}" for n in totals[:, j].mean(axis=0))
        print(f"| {odour} {side} | {means} | {lateral[:, j].mean():+.2f} | "
              f"{walking[j]:.1%} | {gated[j]:+.3f} |")
    print(odour, "paired L minus R source contrasts", (lateral[:, 0]-lateral[:, 1]).tolist(),
          "wins", wins, "pass", bool(passed))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("condition", choices=["DM1", "DM4", "report"])
    condition = parser.parse_args().condition
    if condition == "report":
        for name in ("DM1", "DM4"):
            rec = np.load(f"results/exp49o_{name}.npz")
            np.testing.assert_array_equal(rec["seeds"], list(SEEDS))
            report(name, rec["windows"])
    else:
        run(condition)
