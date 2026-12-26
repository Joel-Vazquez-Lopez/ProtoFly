"""Fresh validation of locked 49zc effects. Columns ordered L1 L4 R1 R4."""
from importlib import import_module

import numpy as np
import pandas as pd

s = import_module("49zc_screen")
p, pair = s.p, s.pair
SEEDS = tuple(range(490201, 490211))
CASES = ("baseline", "local_DM1", "local_DM4")


def records(tag, seeds, idx):
    counts, bins = [], []
    for case in CASES:
        c, prefix, windows, kc, targets = p.read(case, seeds, tag)
        if counts:
            for a, b in zip(ref, (prefix, windows[..., :4], kc, targets)):
                np.testing.assert_array_equal(a, b)
        else:
            ref = prefix, windows[..., :4], kc, targets
        counts.append(c)
        series = []
        for sd in seeds:
            with np.load(f"results/exp{tag}_{case}_{sd}.npz") as r:
                np.testing.assert_array_equal(r["tracked"], idx)
                series.append(r["bins"])
        bins.append(np.stack(series))
        np.testing.assert_array_equal(bins[-1].sum(-1), c[..., idx])
        np.testing.assert_array_equal(bins[-1][..., :4], bins[0][..., :4])
    return np.stack(counts), targets, np.stack(bins)


def memory(counts, targets):
    total = counts[..., targets].sum(-1)
    for o, case in enumerate(CASES[1:]):
        decrease = 100*(1-total[o+1].sum((0, 1))/total[0].sum((0, 1)))
        wins = (total[o+1, ..., o] < total[0, ..., o]).sum()
        print(case, "drop DM1 DM4", decrease, "wins", wins)
        assert decrease[o] >= 30 and abs(decrease[1-o]) < 10 and wins >= 17


def evaluate(c, bins, lock):
    base, a, b = c
    matched, opposite = pair(a, b), pair(b, a)
    signs = lock.sign.to_numpy()
    d = (matched-opposite)*signs
    means = d.mean(0)
    hits = (d.mean((1, 2)) > 0).sum(0)
    increase = (matched-base).mean((0, 1))*signs
    leak = (opposite-base).mean((0, 1))
    passed = ((means.min((0, 1)) >= 2) & (hits == 10) &
              (increase.min(0) >= 1) & (abs(leak).max(0) < 1))
    t = (pair(bins[1], bins[2])-pair(bins[2], bins[1])).mean((0, 1, 2))*signs[:, None]
    table = lock[["root", "name", "sign"]].copy()
    for label, values in zip(("L1", "L4", "R1", "R4"), means.reshape(4, -1)):
        table[label] = values*signs
    table["hits"] = hits
    for o in range(2):
        table["matched_"+p.trials.OD[o]] = increase[o]*signs
        table["opposite_"+p.trials.OD[o]] = leak[o]
    table["onset_ms"] = [next((300+50*j for j, v in enumerate(row[4:]) if v >= .5), -1) for row in t]
    table["passed"] = passed
    return table


if __name__ == "__main__":
    lock = pd.read_csv(s.LOCK)
    idx = lock["index"].to_numpy()
    counts, targets, bins = records("49zc", SEEDS, idx)
    memory(counts, targets)
    table = evaluate(counts[..., idx], bins, lock)
    print(table.to_string(index=False))
    table.to_csv("docs/49zc-test.csv", index=False)
