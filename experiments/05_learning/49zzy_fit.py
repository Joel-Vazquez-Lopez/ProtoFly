"""49zzy. Train on archived half-intensity records only."""
from importlib import import_module

import numpy as np
import pandas as pd

policy = import_module("49z_policy")
ridge = import_module("49zh_active").ridge
trio = import_module("49zzx_routes").TRIO


def groups():
    paths = pd.read_csv("docs/49zzx-routes.csv")
    populations = {"mbon": pd.read_csv("docs/49zzb-model.csv").root.to_numpy(), "trio": np.array(trio)}
    for family, g in paths.groupby("family"):
        end = g.groupby("route").tail(1).root.unique()
        source = g[g.step == 0].root.unique()
        populations[family+"_mid"] = np.setdiff1d(g.root,np.r_[source,end])
        populations[family+"_end"] = end
    return populations


def main():
    roots = np.load("results/exp49j.npz")["roots"]
    pop = groups()
    selected = np.unique(np.concatenate(list(pop.values())))
    ix = np.searchsorted(roots,selected)
    np.testing.assert_array_equal(roots[ix],selected)
    bank = []
    for tag, start, n in [("49za",490101,6),("49zl_far",490601,10),("49zq_far",490801,10)]:
        cases = []
        for name in ("local_DM1","local_DM4"):
            c = policy.read(name,range(start,start+n),tag)[0]
            cases.append(c[...,ix].astype(float))
        bank.append(np.stack(cases))
    counts = np.concatenate(bank,axis=1)
    assert counts.shape == (2,26,2,2,len(selected))
    a, _, _, o = np.indices(counts.shape[:-1])
    y = np.where(a == o,1.,-1.).ravel()
    rows = []
    for group, ids in pop.items():
        x = counts[...,np.searchsorted(selected,ids)].reshape(len(y),-1)
        center,beta = ridge(x,y)
        print(group, x.shape, "nonzero coefficients",np.count_nonzero(beta))
        rows.extend(zip([group]*len(ids),ids,center,beta))
    pd.DataFrame(rows,columns="group root center beta".split()).to_csv("docs/49zzy-model.csv",index=False)
    np.savez_compressed("docs/49zzy-training.npz",roots=selected,counts=counts.astype(np.int32))


if __name__ == "__main__":
    main()
