"""Structural convergence and common silent inputs in the missing population."""
from importlib import import_module

import numpy as np
import pandas as pd

ei = import_module("49zzei_population")


def audit():
    pam,ids,mat = ei.layout()
    ref = pd.read_csv("docs/49zzei-summary.csv")
    np.testing.assert_array_equal(pam.root,ref.root)
    with np.load("docs/49zzei-replay.npz") as f:
        ev = np.split(f["events"],np.cumsum(f["lengths"])[:-1])
    present = np.stack([np.bincount(j[t<9981],minlength=len(ids)) for j,t in (z.T for z in ev)])
    source = present.reshape(4,2,8,-1).sum((0,2))
    hits = (mat@source.T)>0
    np.testing.assert_array_equal(~hits[:,0],ref.no_arrivals)
    nodes = pd.read_csv("docs/49zzeb-nodes.csv").set_index("root")
    with np.load("docs/49zzeb-replay.npz") as f:
        late = f["x"][:, :,0].sum((0,1,2))[nodes.index.get_indexer(ids)]
    pam["degree"] = np.diff(mat.indptr)
    pam["weight"] = np.rint(mat.sum(1).A1/.275).astype(int)
    steps = np.arange(1,9001)
    peak = ((np.exp(-.1/20)**steps-np.exp(-.1/5)**steps)/3).max()
    pam["volley"] = pam.weight*.275*peak
    pam["late_outside"] = (~hits[:,0])&((mat@late)>0)
    pam["other"] = hits[:,1]
    pam = pam[ref.no_arrivals].reset_index(drop=True)
    e = pd.read_csv("docs/49zzeb-edges.csv")
    e = e[(e.weight>0)&e.target.isin(pam.root)]
    assert len(e)==pam.degree.sum() and e.weight.sum()==pam.weight.sum()
    paths = pd.read_csv("docs/49zzeb-paths.csv")
    rows = []
    for side in ["all","left","right"]:
        remaining = set(pam.loc[(pam.degree>0)&((pam.side==side)|(side=="all")),"root"])
        total = len(remaining)
        for k in range(5):
            if not remaining:
                break
            eligible = e[e.target.isin(remaining)]
            ranked = eligible.groupby("source",as_index=False).agg(n=("target","nunique"),weight=("weight","sum"))
            best = ranked.sort_values(["n","weight","source"],ascending=[False,False,True]).iloc[0]
            root = best.source
            remaining -= set(eligible[eligible.source==root].target)
            i = np.searchsorted(ids,root)
            assert ids[i]==root and source[0,i]==0
            rows.append([side,k+1,root,nodes.loc[root,"cell"],nodes.loc[root,"side"],best.n,best.weight,
                         total-len(remaining),total,source[1,i],root in set(paths.relay)])
    s = pd.DataFrame(rows,columns="scope rank source cell side added weight cumulative total other_events relay".split())
    pam["path"] = pam.root.isin(paths.loc[paths.w2>0,"target"])
    pam["joint"] = pam.root.isin(paths.loc[paths.joint,"target"])
    return pam,s


if __name__=="__main__":
    p,s = audit()
    print(p.assign(none=p.degree==0,enough=p.volley>7).groupby("side").agg(
          dict(root="size",none="sum",enough="sum",late_outside="sum",other="sum",path="sum",joint="sum",volley="max")))
    print(s.to_string(index=False))
    p.to_csv("docs/49zzek-targets.csv",index=False)
    s.to_csv("docs/49zzek-sources.csv",index=False)
