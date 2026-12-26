"""49r. Run under PYTHONPATH=src with DM1, DM4, then report."""
import argparse
from importlib import import_module

import numpy as np

lateral = import_module("49o_lateral")
memory = import_module("49m_memory")
SEEDS = range(49601, 49607)


def add_common(brain):
    from brian2 import PoissonGroup, Synapses, Hz, ms
    from protofly.connectome.known_neurons import antennal_orco_root_ids

    orco = antennal_orco_root_ids(brain.ann, substrate_root_ids=brain.index)
    types = brain.ann.set_index("root_id").cell_type
    pairs = [(side, brain.index[r]) for side in ("left", "right") for r in orco[side]
             if types[r] not in ("ORN_DM1", "ORN_DM4")]
    sides, targets = map(np.array, zip(*pairs))
    assert not np.isin(targets, brain.glom["DM1"] + brain.glom["DM4"]).any()
    print("Common L/R", (sides == "left").sum(), (sides == "right").sum(), flush=True)
    pg = PoissonGroup(len(targets), rates=0 * Hz)
    links = Synapses(pg, brain.neurons, model="w : volt", on_pre="v_post += w")
    links.connect(i=np.arange(len(targets)), j=targets)
    links.w = brain.DEFAULT_PARAMS["w_syn"] * 250
    brain.neurons.rfc[targets] = 0 * ms
    brain.net.add(pg, links)
    return pg, sides


def report(seeds=SEEDS, tag="49r"):
    trials = []
    for name in ("DM1", "DM4"):
        with np.load(f"results/exp{tag}_{name}.npz") as rec:
            np.testing.assert_array_equal(rec["seeds"], list(seeds))
            lateral.report(name, rec["windows"])
            trials.append(rec["activity"])
            print(name, "KC fraction", (trials[-1] > 0).mean(axis=(0, 2)))
    # Seed, source side, odour, KC. The first six pairs train the update.
    kc_trials = np.stack(trials, axis=2).reshape(12, 2, -1)
    with np.load("results/exp49l_49103.npz") as reference:
        kc = reference["kc"]
    with np.load("results/exp49j.npz") as old:
        mask = np.isin(old["post"], old["sources"])
        weights = np.bincount(old["pre"][mask], weights=abs(old["signed"][mask]),
                              minlength=len(old["roots"]))[kc]
    fractions = []
    for label in (0, 1, None):
        d = memory.depression(memory.schedule(kc_trials[:6], label))
        fractions.append(memory.score(kc_trials[6:], weights, d))
    control = abs(np.diff(fractions[2].mean(axis=0)).item()) < .05
    for j, values in enumerate(fractions):
        print(j, "mean", values.mean(axis=0))
        if j != 2:
            gap = values[:, j] - values[:, 1-j]
            print("pass", control and gap.mean() >= .1 and np.all(gap > 0))
        else:
            print("control", control)
    for k, row in enumerate(zip(*fractions)):
        print(f"| {seeds[3+k//2]} {'LR'[k%2]} | " +
              " | ".join(f"{u:.2%} / {v:.2%}" for u, v in row) + " |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("condition", choices=["DM1", "DM4", "report"])
    parser.add_argument("--stronger", action="store_true", help="Run the fixed 49t protocol")
    args = parser.parse_args()
    condition = args.condition
    seeds, rates, tag = ((range(49701, 49707), (50, 10), "49t") if args.stronger
                         else (SEEDS, (20, 4), "49r"))
    if condition == "report":
        report(seeds, tag)
    else:
        lateral.run(condition, seeds=seeds, common=add_common, rates=rates, tag=tag)
