"""Reconcile qualifying signed terminal inputs and all fixed PAM inputs."""
from importlib import import_module
import numpy as np
import pandas as pd


def terminal():
    d = pd.read_csv("docs/49zzde-nodes.csv")
    e = pd.read_csv("docs/49zzde-edges.csv")
    s,p = import_module("49zzde_signed").audit(d,e)
    pd.testing.assert_frame_equal(s,pd.read_csv("docs/49zzde-summary.csv"))
    pd.testing.assert_frame_equal(p,pd.read_csv("docs/49zzde-paths.csv"))
    assert (p.predicted==-1).all() and p.endpoint.nunique()==5 and len(p)==10
    sign = d.set_index("root").sign
    pam = d[d.pam].root
    internal = e[~e.target.isin(pam)&(e.source.map(sign)*np.sign(e.weight)==e.target.map(sign))]
    seen = set(d[d.detector].root)
    while True:
        new = set(internal[internal.source.isin(seen)].target)-seen
        if not new:
            break
        seen.update(new)
    t = e[e.source.isin(seen)&e.target.isin(pam)].copy()
    assert set(t.target)==set(p.endpoint) and not t.duplicated(["source","target"]).any()
    t["sign"] = t.source.map(sign)
    assert (t.sign*t.weight<0).all()
    return t,d.set_index("root")


def collect():
    t,d = terminal()
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    t["cell"] = ann.cell_type.iloc[np.searchsorted(roots,t.source)].to_numpy()
    print(t.to_string(index=False))
    targets = np.searchsorted(roots,np.unique(t.target))
    mask = np.isin(v,targets)
    with np.load("results/exp49j.npz") as f:
        mask &= ~np.isin(u,f["sources"])
    pre,post,weight = u[mask],v[mask],w[mask]
    rows = []
    for tag in ["bp","bs"]:
        for panel in ["LB3c","LB3d"]:
            for h in range(8):
                with np.load(f"results/exp49zz{tag}_{panel}_{h}.npz") as r:
                    x = r["whole"][0].astype(int)
                np.testing.assert_array_equal(x[np.searchsorted(roots,d.index)],d[f"{tag}_{panel}_{h}"])
                for i in targets:
                    edges = t[t.target==roots[i]]
                    m = post==i
                    q = m&np.isin(roots[pre],edges.source)
                    rows.append([tag,panel,h,roots[i],ann.cell_type.iloc[i],ann.side.iloc[i],x[i],
                                 x[pre[q]]@weight[q],x[pre[m]]@weight[m]])
    return pd.DataFrame(rows,columns="tag panel history root cell side spikes terminal total".split())


def audit(g):
    t,d = terminal()
    rows = []
    for (tag,root),part in g.groupby(["tag","root"]):
        edges = t[t.target==root]
        for r in part.itertuples():
            col = f"{tag}_{r.panel}_{r.history}"
            assert d.loc[root,col]==r.spikes and d.loc[edges.source,col].to_numpy()@edges.weight.to_numpy()==r.terminal
        a,b = [part[part.panel==s].sort_values("history") for s in ["LB3c","LB3d"]]
        for key in ["terminal","total"]:
            delta = a[key].to_numpy()-b[key].to_numpy()
            ok = delta<0
            rows.append([tag,root,a.cell.iloc[0],a.side.iloc[0],key,a.spikes.sum(),b.spikes.sum(),
                         a[key].mean(),b[key].mean(),delta.mean(),ok.sum(),ok[::2].sum(),ok[1::2].sum(),
                         delta.mean()<0 and ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3])
    return pd.DataFrame(rows,columns="tag root cell side component sugar_spikes other_spikes sugar other gain n even odd passed".split())


if __name__=="__main__":
    d = collect()
    s = audit(d)
    print(s.to_string(index=False))
    d.to_csv("docs/49zzdf-inputs.csv",index=False)
    s.to_csv("docs/49zzdf-summary.csv",index=False)
