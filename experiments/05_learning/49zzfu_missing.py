"""Persistent absence of positive afferent activity."""
from importlib import import_module

import numpy as np
import pandas as pd

fs = import_module("49zzfs_silence")


def collect():
    _,ids,_ = fs.ei.layout()
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    counts = np.zeros((112,len(ids)),int)
    for k,c,t in fs.recordings():
        counts[k] = np.bincount(c,minlength=len(roots))[np.searchsorted(roots,ids)]
    return counts


def audit(counts):
    pam,ids,mat = fs.ei.layout()
    with np.load("docs/49zzfs-replay.npz") as f:
        early = np.stack([np.bincount(ev[:,0],minlength=len(ids))
                          for ev in np.split(f["events"],np.cumsum(f["lengths"])[:-1])])
    with np.load("docs/49zzfs-metrics.npz") as f:
        drive = f["drive"]
    np.testing.assert_allclose((mat@early.T).T,drive)
    assert (counts>=early).all()
    old = pd.read_csv("docs/49zzek-targets.csv").query("degree>0")
    cells = pd.read_csv("docs/49zzfs-cells.csv")
    np.testing.assert_array_equal(cells.root,pam.root)
    d = cells.query("silent and subset=='no_arrival'")[["root","side","cell"]].copy()
    assert len(d)==109
    d["previous"] = d.root.isin(old.root)
    idx = pd.Index(pam.root).get_indexer(d.root)
    for label,q in fs.panels(drive).items():
        d[label] = q[:,idx].sum(0)>0
    d["persistent"] = ~drive[:,idx].any(0)
    e = pd.read_csv("docs/49zzeb-edges.csv").query("weight>0")
    p = e[e.target.isin(d[d.persistent].root)]
    n = pd.read_csv("docs/49zzeb-nodes.csv").set_index("root").loc[ids].reset_index()
    n["targets"] = n.root.map(p.groupby("source").target.nunique()).fillna(0).astype(int)
    n["late"] = (counts-early).sum(0)
    n["eligible"] = (n.targets>0)&~(n.mb|n.pam|n.stimulated|n.cell.eq("DPM"))&~counts.any(0)
    for label,q in fs.panels(early).items():
        n[label] = (q>0).sum(0)
    for name,m in dict(dpm=n.cell=="DPM",other=n.cell!="DPM",eligible=n.eligible).items():
        d[name] = d.root.isin(p[p.source.isin(n[m].root)].target)
    rows = []
    for side in ["left","right","all"]:
        sub = e if side=="all" else e[e.target.isin(pam[pam.side==side].root)]
        z = n[n.root.isin(sub.source)]
        rows.append([side,len(z),z[["A_c","A_d","B_c","B_d"]].any(axis=1).sum(),
                     *[(z[k]>0).sum() for k in ["full_c","full_d","omit"]]])
    return d.reset_index(drop=True),n,pd.DataFrame(rows,columns="side sources subsets full_c full_d omit".split())


if __name__=="__main__":
    counts = collect()
    d,n,s = audit(counts)
    print(d.groupby("side").sum(numeric_only=True).to_string())
    print(n.query("targets>0")[["targets","late","pam","stimulated","mb","eligible"]].sum(),(n.targets>0).sum())
    print(s.to_string(index=False))
    for label,q in [("cells",d),("sources",n),("activity",s)]:
        q.to_csv("docs/49zzfu-"+label+".csv",index=False)
    np.savez_compressed("docs/49zzfu-replay.npz",counts=counts)
