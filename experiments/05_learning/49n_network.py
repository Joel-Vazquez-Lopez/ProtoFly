"""49n. Express the frozen 49m memory in the 49l brain. Run with PYTHONPATH=src."""
import argparse
from importlib import import_module
from pathlib import Path

import numpy as np

memory = import_module("49m_memory")


def run(assignment):
    brain = import_module("49l_replay")
    counts, windows, kc, targets = memory.replay.load_trials()
    np.testing.assert_array_equal(kc, brain.kc)
    np.testing.assert_array_equal(targets, brain.mb_pam)
    old = np.load("results/exp49j.npz")
    np.testing.assert_array_equal(old["roots"], sorted(brain.index))
    motor = np.load("results/exp49l_49103.npz")["motor"]
    baseline = counts[:, 0]
    changes = memory.memories(baseline, kc)
    odours = (brain.CSP, brain.CSM)
    d = changes[("DM1", "DM4", "control").index(assignment)]
    factor = np.ones(len(brain.index))
    factor[kc] -= d
    assert factor.min() > 0
    weights = np.asarray(brain.synapses.w_[:]).copy()
    np.testing.assert_array_equal(brain.trial(odours[0], 49103), baseline[0, 0])
    weights[brain.plastic] *= factor[brain.pre_idx[brain.plastic]]
    brain.synapses.w_[:] = weights
    print(assignment, "KCs changed", (d > 0).sum(), "minimum factor", factor.min(), flush=True)
    for sd in memory.replay.SEEDS[6:]:
        path = Path(f"results/exp49n_{assignment}_{sd}.npz")
        if path.exists():
            continue
        post = np.stack([brain.trial(odour, sd) for odour in odours])
        temp = path.with_suffix(".tmp.npz")
        np.savez_compressed(temp, post=post, seed=sd, d=d, assignment=assignment)
        temp.replace(path)
        print(sd, post[:, targets].sum(axis=-1), post[:, motor].tolist(), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("assignment", choices=["DM1", "DM4", "control"])
    run(parser.parse_args().assignment)
