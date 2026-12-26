"""49ze. One paired intervention on the strongest locked direct route."""
from importlib import import_module

import numpy as np
import pandas as pd

v = import_module("49zc_validate")


def choice():
    lock = pd.read_csv(v.s.LOCK)
    test = pd.read_csv("docs/49zc-test.csv")
    np.testing.assert_array_equal(lock.root, test.root)
    return lock[(lock.depth == 1) & test.passed].iloc[0]


def loss_gate(intact, cut):
    loss = intact-cut
    wins = (loss.mean((1, 2)) > 0).sum()
    ratio = loss.mean(0)/intact.mean(0)
    return ratio, wins, bool((ratio >= .5).all() and wins >= 9)


def report():
    cell = choice()
    raw = []
    for tag in ("49zc", "49ze"):
        cases = []
        for case in v.CASES[1:]:
            c, _, _, _, targets = v.p.read(case, v.SEEDS, tag)
            if tag == "49ze":
                for sd in v.SEEDS:
                    with np.load(f"results/exp49zc_{case}_{sd}.npz") as r, np.load(
                            f"results/exp49ze_{case}_{sd}.npz") as z:
                        np.testing.assert_array_equal(z["cut_roots"], [int(cell.path.split()[0]), cell.root])
                        for key in ("prefix", "tracked", "targets", "motor", "kc"):
                            np.testing.assert_array_equal(r[key], z[key])
                        for key in ("windows", "bins"):
                            np.testing.assert_array_equal(r[key][..., :4], z[key][..., :4])
                        np.testing.assert_array_equal(z["bins"].sum(-1), z["counts"][..., z["tracked"]])
            cases.append(c)
        a, b = cases
        m, u = v.pair(a, b), v.pair(b, a)
        drop = 100*(1-m[..., targets].sum((0, 1, 3))/u[..., targets].sum((0, 1, 3)))
        print(tag, "MBON reduction", drop)
        raw.extend([m[..., cell["index"]], u[..., cell["index"]]])
    m, u, mc, uc = raw
    ratio, wins, passed = loss_gate(cell.sign*(m-u), cell.sign*(mc-uc))
    print(cell["name"], "wins", wins, "pass", passed and (drop >= 30).all())
    df = pd.DataFrame([x.mean(0).ravel() for x in raw]+[ratio.ravel()],
                      index=["matched", "opposite", "cut matched", "cut opposite", "fraction lost"],
                      columns=["L1", "L4", "R1", "R4"])
    print(df)
    df.to_csv("docs/49ze-test.csv")


if __name__ == "__main__":
    report()
