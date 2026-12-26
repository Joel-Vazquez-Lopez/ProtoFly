"""49w. Repeat the strong blend with independent seeds and compare reward updates."""
import argparse
from importlib import import_module

import numpy as np

mix = import_module("49r_mixture")
rates = import_module("49v_rates")
SEEDS = range(49801, 49807)


def report():
    mix.report(SEEDS, "49w")
    kc = np.load("results/exp49l_49103.npz")["kc"]
    with np.load("results/exp49j.npz") as old:
        mask = np.isin(old["post"], old["sources"])
        w = np.bincount(old["pre"][mask], weights=abs(old["signed"][mask]),
                        minlength=len(old["roots"]))[kc]
    data = [np.load(f"results/exp49w_{o}.npz")["activity"] for o in ("DM1", "DM4")]
    trials = np.stack(data, axis=2).reshape(12, 2, -1)
    balanced, side, margin, passed = rates.controls.evaluate(trials, w, rule=rates.rate_rule)
    print("worst", max(balanced.values()), "margin", margin, "sides", side)
    for j in (0, 1):
        d = rates.rate_rule(mix.memory.schedule(trials[:6], j))
        values = mix.memory.score(trials[6:], w, d)
        gap = values[:, j] - values[:, 1-j]
        passed = passed and gap.mean() >= .1 and np.all(gap > 0)
        print(j, "mean", values.mean(axis=0)*100, "gap", gap.mean()*100,
              "individual", np.round(gap*100, 2).tolist())
    print("count rule", passed)
    for name in ("DM1", "DM4"):
        points = np.concatenate([np.load(f"results/exp49s_{tag}_{name}.npz")["points"]
                                 for tag in ("49t", "49w")])
        yaw = np.unwrap(points[..., 2], axis=-1)
        print(name, "pooled", (((yaw[..., -1] - yaw[..., 0]) * [1,-1]) > 0).sum(axis=0))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("condition", choices=["DM1", "DM4", "report"])
    condition = parser.parse_args().condition
    if condition == "report":
        report()
    else:
        mix.lateral.run(condition, seeds=SEEDS, common=mix.add_common, rates=(50, 10), tag="49w")
