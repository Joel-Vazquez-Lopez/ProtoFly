"""49x. Whole-brain expression of the 49w count rule. See docs/49x-expression.md."""
import argparse
from importlib import import_module

import numpy as np

repeat = import_module("49w_repeat")
network = import_module("49n_analyse")
OD = ("DM1", "DM4")
CASES = ("baseline", "DM1", "DM4", "control")
SEEDS = repeat.SEEDS[3:]


def depression(condition):
    data = [np.load(f"results/exp49w_{name}.npz")["activity"][:3] for name in OD]
    training = np.stack(data, axis=2).reshape(6, 2, -1)
    if condition == "baseline":
        return np.zeros(training.shape[-1])
    reward = None if condition == "control" else OD.index(condition)
    return repeat.rates.rate_rule(repeat.mix.memory.schedule(training, reward))


def run(condition):
    from brian2 import Hz, ms, seed

    brain = import_module("49l_replay")
    lateral = repeat.mix.lateral
    motor, pg, common_sides = lateral.prepare(brain, repeat.mix.add_common)
    np.testing.assert_array_equal(brain.kc, np.load("results/exp49l_49103.npz")["kc"])
    np.testing.assert_array_equal(brain.mb_pam, np.load("results/exp49j.npz")["sources"])
    factors = np.ones(len(brain.index))
    factors[brain.kc] -= depression(condition)
    assert np.all(factors > 0)
    weights = np.asarray(brain.synapses.w_[:]).copy()
    weights[brain.plastic] *= factors[brain.pre_idx[brain.plastic]]
    brain.synapses.w_[:] = weights
    brain.net.store("expressed")
    roots = np.array(sorted(brain.index))
    counts = np.zeros((3, 2, 2, len(roots)), dtype=np.int32)
    for o, odour in enumerate(OD):
        reference = np.load(f"results/exp49w_{odour}.npz")
        np.testing.assert_array_equal(reference["seeds"][3:], list(SEEDS))
        sides = brain.ann.set_index("root_id").side.reindex(roots[brain.glom[odour]]).to_numpy()
        for k, sd in enumerate(SEEDS):
            for j, source in enumerate(("left", "right")):
                brain.net.restore("expressed")
                seed(sd)
                brain.pgs[odour].rates = np.where(sides == source, 100, 20) * Hz
                pg.rates = np.where(common_sides == source, 50, 10) * Hz
                brain.net.run(1000 * ms)
                times = np.asarray(brain.mon.t / ms)
                cells = np.asarray(brain.mon.i)
                trial = counts[k, j, o]
                trial[:] = np.bincount(cells[times >= 100], minlength=len(roots))
                if condition == "baseline":
                    np.testing.assert_array_equal(trial[brain.kc], reference["activity"][k+3, j])
                    for i, cell in enumerate(motor):
                        window = np.histogram(times[cells == cell], np.arange(100, 1001, 50))[0]
                        np.testing.assert_array_equal(window, reference["windows"][k+3, j, i])
                print(odour, sd, source, trial[brain.mb_pam].sum(), flush=True)
    np.savez_compressed(f"results/exp49x_{condition}.npz", counts=counts, motor=motor,
                        targets=brain.mb_pam, d=depression(condition), seeds=list(SEEDS))


def report():
    blocks = []
    for case in CASES:
        with np.load(f"results/exp49x_{case}.npz") as rec:
            np.testing.assert_array_equal(rec["d"], depression(case))
            np.testing.assert_array_equal(rec["seeds"], list(SEEDS))
            if blocks:
                np.testing.assert_array_equal(motor, rec["motor"])
                np.testing.assert_array_equal(targets, rec["targets"])
            motor, targets = rec["motor"], rec["targets"]
            blocks.append(rec["counts"])
    counts = np.stack(blocks)
    mb = counts[..., targets].sum(axis=-1)
    movement = counts[..., motor]
    steer = movement[..., 0] - movement[..., 1]
    walk = movement[..., 2:].sum(axis=-1)
    for j, case in enumerate(CASES):
        for o, odour in enumerate(OD):
            vals = [m[j, :, :, o].mean(axis=0) for m in (mb, steer, walk)]
            print(f"| {case} | {odour} | " + " | ".join(f"{l:.2f} / {r:.2f}" for l,r in vals) + " |")
    pairs = mb.reshape(4, 6, 2)
    for k in range(3):
        loss, passed = network.evaluate(pairs[0], pairs[k+1], k)
        print(CASES[k+1], "loss", loss*100, "pass", passed,
              "lower", (pairs[k+1] < pairs[0]).sum(axis=0))
    for j in (0, 1):
        print(OD[j], "matched below opposite", (pairs[j+1,:,j] < pairs[2-j,:,j]).sum())
    for i, row in enumerate(pairs.transpose(1, 0, 2)):
        print(f"| {SEEDS[i//2]} {'LR'[i%2]} | " + " | ".join(f"{u} / {v}" for u,v in row) + " |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("condition", choices=[*CASES, "report"])
    condition = parser.parse_args().condition
    if condition == "report":
        report()
    else:
        run(condition)
