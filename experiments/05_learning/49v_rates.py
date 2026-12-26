"""49v. Test one normalised spike-count update on saved mixed inputs."""
from importlib import import_module

import numpy as np

controls = import_module("49u_controls")
memory = controls.memory


def rate_rule(events):
    r = u = 0
    for counts, reward in events:
        if reward:
            r = r + counts
        else:
            u = u + counts
    return 1 - np.exp(-3 * np.maximum(r - u, 0) / (r + u + 1))


def report():
    kc = np.load("results/exp49l_49103.npz")["kc"]
    with np.load("results/exp49j.npz") as old:
        mask = np.isin(old["post"], old["sources"])
        w = np.bincount(old["pre"][mask], weights=abs(old["signed"][mask]),
                        minlength=len(old["roots"]))[kc]
    tables = []
    for tag in ("49r", "49t"):
        activity = [np.load(f"results/exp{tag}_{o}.npz")["activity"] for o in ("DM1", "DM4")]
        trials = np.stack(activity, axis=2).reshape(12, 2, -1)
        balanced, side, margin, passed = controls.evaluate(trials, w, rule=rate_rule)
        tables.append(balanced)
        print(tag, "balanced pass", passed, "worst", max(balanced.values()), "margin", margin)
        for j in (0, 1):
            d = rate_rule(memory.schedule(trials[:6], j))
            values = memory.score(trials[6:], w, d)
            gap = values[:, j] - values[:, 1-j]
            passed = passed and gap.mean() >= .1 and np.all(gap > 0)
            print(tag, j, "means", values.mean(axis=0)*100, "gap", gap.mean()*100,
                  "points", np.round(gap*100, 2).tolist())
        print("Overall", passed)
    for indices in tables[0]:
        print("| " + ", ".join(map(str, indices)) + " | " +
              " | ".join(f"{100*table[indices]:.3f}" for table in tables) + " |")


if __name__ == "__main__":
    report()
