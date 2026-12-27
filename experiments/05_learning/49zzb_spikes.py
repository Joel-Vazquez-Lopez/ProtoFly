"""49zzb. Frozen scoring functions with count inputs only."""
from importlib import import_module

import numpy as np
import pandas as pd

MODELS = ("total", "ratio", "ridge")
LOCK = "docs/49zzb-model.csv"


def score(name, mbon, kc, beta):
    if name == "total":
        return -mbon.sum(-1)
    if name == "ratio":
        return -mbon.sum(-1)/np.maximum(1, kc.sum(-1))
    if name == "ridge":
        return mbon @ beta
    raise ValueError(name)


def pairs(s):
    # Last axes of s are side and odor. Positive difference favours DM1.
    return s[..., :, 0]-s[..., ::-1, 1]


def main():
    policy = import_module("49z_policy")
    roots = np.load("results/exp49j.npz")["roots"]
    ids = np.load("results/exp49zy.npz")["ids"]
    kc = np.searchsorted(roots, ids)
    np.testing.assert_array_equal(roots[kc], ids)
    targets = np.load("results/exp49j.npz")["sources"]

    def load(tag, seeds, cases):
        rows = []
        for case in cases:
            c, _, _, _, mb = policy.read(case, seeds, tag)
            np.testing.assert_array_equal(mb, targets)
            rows.append((c[..., mb], c[..., kc]))
        return [np.stack(parts) for parts in zip(*rows)]

    cases = ["local_DM1", "local_DM4"]
    train, _ = load("49za", range(490101, 490107), cases)
    x = train.reshape(-1, 30)
    a, _, _, o = np.indices(train.shape[:-1])
    y = np.where(a == o, 1., -1.).ravel()
    sd = np.maximum(1., x.std(0))
    z = (x-x.mean(0))/sd
    beta = np.linalg.solve(z.T@z+10*np.eye(30), z.T@y)/sd
    # The intercept cancels in a within-trial comparison.
    pd.DataFrame(dict(root=roots[targets], beta=beta)).to_csv(LOCK, index=False)
    rows = []
    for tag, start in [("49zl_far",490601), ("49zq_far",490801)]:
        m, k = load(tag, range(start, start+10), cases+["baseline"])
        for name in MODELS:
            d = pairs(score(name, m, k, beta))
            for i, layout in np.ndindex(10, 2):
                rows.append([name, start+i, layout, *d[:,i,layout]])
    df = pd.DataFrame(rows, columns="model seed layout DM1 DM4 baseline".split())
    df.to_csv("docs/49zzb-screen.csv", index=False)
    ranking = []
    for name in MODELS:
        g = df[df.model == name]
        yes, no = g.DM1 > 0, g.DM4 < 0
        counts = np.stack([r.groupby(g.layout).sum() for r in (yes,no)])
        switches = (yes & no).groupby(g.layout).sum()
        passed = counts.sum() >= 68 and counts.min() >= 16 and switches.min() >= 14
        print(name, counts.tolist(), counts.sum(), switches.tolist(), passed)
        print("cohorts", (yes.astype(int)+no).groupby(g.seed//100).sum().tolist(),
              "baseline DM1, left, ties", (g.baseline>0).sum(), (g.baseline*(1-2*g.layout)>0).sum(), (g.baseline==0).sum())
        ranking.append((bool(passed), counts.min(), counts.sum(), -MODELS.index(name), name))
    print("selected", max(ranking))


if __name__ == "__main__":
    main()
