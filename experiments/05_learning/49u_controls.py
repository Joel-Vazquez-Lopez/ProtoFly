"""49u. Enumerate balanced schedules on previously saved 49r and 49t counts."""
from importlib import import_module
from itertools import combinations

import numpy as np

memory = import_module("49m_memory")


def evaluate(trials, weights, rule=memory.depression):
    def contrast(dm1):
        events = ((row[o], (k in dm1) == (o == 0))
                  for k, row in enumerate(trials[:6]) for o in (k % 2, 1-k % 2))
        d = rule(events)
        removed = memory.score(trials[6:], weights, d)
        return removed[:, 0] - removed[:, 1]

    balanced = {tuple(i+1 for i in indices): abs(contrast(indices).mean())
                for indices in combinations(range(6), 3)}
    consistent = np.stack((contrast(range(6)), -contrast(())))
    side = consistent.reshape(2, 3, 2).mean(axis=1)
    worst = max(balanced.values())
    margin = consistent.mean(axis=1).min() - worst
    passed = worst < .05 and margin >= .05 and (side > 0).all()
    return balanced, side, margin, passed


def report():
    kc = np.load("results/exp49l_49103.npz")["kc"]
    with np.load("results/exp49j.npz") as old:
        mask = np.isin(old["post"], old["sources"])
        weights = np.bincount(old["pre"][mask], weights=abs(old["signed"][mask]),
                              minlength=len(old["roots"]))[kc]
    tables = []
    for tag in ("49r", "49t"):
        activity = [np.load(f"results/exp{tag}_{o}.npz")["activity"] for o in ("DM1", "DM4")]
        trials = np.stack(activity, axis=2).reshape(12, 2, -1)
        balanced, side, margin, passed = evaluate(trials, weights)
        tables.append(balanced)
        print(tag, "pass", bool(passed), "min/median/max in points",
              np.percentile(list(balanced.values()), [0, 50, 100])*100,
              "margin", margin*100, "reward rows, L/R columns", side*100)
    for indices in tables[0]:
        print("| " + ", ".join(map(str, indices)) + " | " +
              " | ".join(f"{100*table[indices]:.3f}" for table in tables) + " |")


if __name__ == "__main__":
    report()
