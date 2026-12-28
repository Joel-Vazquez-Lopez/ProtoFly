"""Reconcile presynaptic count products at CB0631."""
from importlib import import_module
import numpy as np
import pandas as pd


def collect():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    i = np.searchsorted(roots,720575940638663221)
    mask = v==i
    with np.load("results/exp49j.npz") as f:
        mask &= ~np.isin(u,f["sources"])
    pre,weight = u[mask],w[mask]
    d = pd.DataFrame(dict(root=roots[pre],cell=ann.cell_type.iloc[pre].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[pre].fillna("untyped").to_numpy(),weight=weight))
    assert d.root.is_unique
    for row in pd.read_csv("docs/49zzcw-inputs.csv").itertuples():
        with np.load(f"results/exp49zz{row.tag}_{row.panel}_{row.history}.npz") as r:
            d[f"{row.tag}_{row.panel}_{row.history}"] = weight*r["whole"][0,pre].astype(int)
    return d


def audit(d):
    ref = pd.read_csv("docs/49zzcw-inputs.csv")
    for row in ref.itertuples():
        x = d[f"{row.tag}_{row.panel}_{row.history}"]
        assert x.clip(lower=0).sum()==row.positive and x.clip(upper=0).sum()==row.negative
    rows = []
    for tag in ["bp","bs"]:
        g = d[["root","cell","side","weight"]].copy()
        for panel in ["LB3c","LB3d"]:
            v = d[[f"{tag}_{panel}_{h}" for h in range(8)]]
            g[panel] = v.mean(1)
            g[panel+"_share"] = g[panel].clip(upper=0)/g[panel].clip(upper=0).sum()
            if tag=="bp" and panel=="LB3c":
                lead = g[panel].idxmin()
            residual = v.sum()-v.loc[lead]
            print(tag,panel,residual.mean(),(residual<0).sum())
        g["tag"] = tag
        g["change"] = g.LB3c-g.LB3d
        rows.append(g)
    return pd.concat(rows,ignore_index=True)


if __name__=="__main__":
    d = collect()
    s = audit(d)
    for _,g in s.groupby("tag"):
        print(g.nsmallest(3,"LB3c").to_string(index=False))
        print(g[g.cell!="CB0573"].nsmallest(3,"change").to_string(index=False))
    d.to_csv("docs/49zzcx-sources.csv",index=False)
    s.to_csv("docs/49zzcx-summary.csv",index=False)
