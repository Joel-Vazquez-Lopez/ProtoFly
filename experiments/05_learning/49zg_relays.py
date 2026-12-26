"""Exploratory 49zg stage comparison using the frozen 49zc routes."""
from importlib import import_module

import numpy as np
import pandas as pd

v = import_module("49zc_validate")


def classify(values):
    other = values[[0, 1, 3]]
    sign = np.sign(other.mean())
    if (sign*other < 2).any():
        return "inconclusive"
    return "weak" if sign*values[2] < 2 else "pass"


def report():
    lock = pd.read_csv(v.s.LOCK)
    roots = np.load("results/exp49j.npz")["roots"]
    mean = v.s.contrast(v.SEEDS, "49zc").mean(0).reshape(4, -1)
    counts = [v.p.read(case, v.SEEDS, "49zc")[0] for case in v.CASES]
    rows = []
    for route in lock[lock.descending].itertuples():
        clean = True
        for stage, root in enumerate(route.path.split(" / ")[::2]):
            idx, = np.flatnonzero(roots == int(root))
            values = mean[:, idx]
            status = classify(values)
            if not values.any():
                print(root, "max", max(x[..., idx].max() for x in counts),
                      "unequal", np.count_nonzero(counts[1][..., idx]-counts[2][..., idx]))
            rows.append([route.name, stage, root, *values, status, clean and status == "weak"])
            clean = clean and status == "pass"
    return pd.DataFrame(rows, columns="target stage root L1 L4 R1 R4 status first_weak".split())


if __name__ == "__main__":
    table = report()
    print(table.to_string(index=False))
    table.to_csv("docs/49zg-test.csv", index=False)
