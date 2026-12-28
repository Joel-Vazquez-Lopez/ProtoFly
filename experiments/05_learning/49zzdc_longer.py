"""Enumerate and score three-edge positive CB0573 to PAM paths."""
from importlib import import_module
import numpy as np
import pandas as pd


def collect():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    bp = import_module("49zzbp_specificity")
    d = pd.read_csv("docs/49zzcv-targets.csv")
    pd.testing.assert_frame_equal(import_module("49zzcv_targets").score(d),d)
    d = d[d.pass_both]
    assert d.target.nunique()==41
    pam = pd.read_csv("docs/49zzbp-pam.csv").drop_duplicates("root")
    assert len(pam)==307
    ids = np.searchsorted(roots,pam.root)
    ban = np.r_[ids,np.searchsorted(roots,bp.cb),*[np.searchsorted(roots,bp.bn.subtype_roots(k)) for k in bp.types]]
    with np.load("results/exp49j.npz") as f:
        mod = f["sources"]
    mask = (w>0)&~np.isin(u,mod)
    def edges(q,x,y,z):
        return pd.DataFrame({x:roots[u[q]],y:roots[v[q]],z:w[q]})
    first = d[d.weight>0][["source","origin","target","weight"]].rename(columns={"target":"first","weight":"w1"})
    first = first[~first["first"].isin(roots[ban])]
    assert not first.source.isin(roots[mod]).any()
    second = edges(mask&np.isin(u,np.searchsorted(roots,first["first"]))&~np.isin(v,ban),"first","relay","w2")
    last = edges(mask&np.isin(v,ids),"relay","pam","w3")
    paths = first.merge(second,on="first").merge(last,on="relay")
    paths = paths[paths["first"]!=paths.relay].copy()
    paths["side"] = paths.pam.map(pam.set_index("root").side)
    paths["strong"] = paths[["w1","w2","w3"]].min(axis=1)>=5
    targets = np.searchsorted(roots,np.union1d(paths.relay,paths.pam))
    cells = pd.DataFrame(dict(root=roots[targets],cell=ann.cell_type.iloc[targets].to_numpy(),
                              side=ann.side.iloc[targets].to_numpy(),pam=np.isin(targets,ids)))
    for tag in ["bp","bs"]:
        for panel in bp.types:
            for h in range(8):
                with np.load(f"results/exp49zz{tag}_{panel}_{h}.npz") as r:
                    cells[f"{tag}_{panel}_{h}"] = r["whole"][0,targets].astype(int)
    return paths,cells


def audit(paths,cells):
    assert paths[["source","first","relay","pam"]].nunique(axis=1).eq(4).all()
    assert paths[["w1","w2","w3"]].min(axis=1).gt(0).all()
    assert set(paths.relay)==set(cells[~cells.pam].root)
    assert set(paths.pam)==set(cells[cells.pam].root)
    g = cells.copy()
    for tag in ["bp","bs"]:
        a,b = [g[[f"{tag}_{k}_{h}" for h in range(8)]].to_numpy() for k in ["LB3c","LB3d"]]
        z = a-b
        g[tag+"_silent"] = (a+b).sum(1)==0
        g[tag+"_gain"] = z.mean(1)
        g[tag+"_n"] = (z>0).sum(1)
        g[tag] = (z.mean(1)>=1)&((z>0).sum(1)>=7)&((z[:,::2]>0).sum(1)>=3)&((z[:,1::2]>0).sum(1)>=3)
        ref = pd.read_csv(f"docs/49zz{tag}-pam.csv")
        for panel in ["LB3c","LB3d"]:
            values = ref[ref.panel==panel].pivot(index="root",columns="history",values="spikes")
            np.testing.assert_array_equal(g.loc[g.pam,[f"{tag}_{panel}_{h}" for h in range(8)]],
                                          values.loc[g.loc[g.pam,"root"]])
    g["passed"] = g.bp&g.bs
    return g


if __name__=="__main__":
    paths,cells = collect()
    g = audit(paths,cells)
    print(paths.groupby(["origin","side"]).agg(n=("pam","size"),strong=("strong","sum"),
                                                   relays=("relay","nunique"),targets=("pam","nunique")))
    for p in (paths,paths[paths.strong]):
        print(len(p),p["first"].nunique(),p.relay.nunique(),p.pam.nunique())
    for _,q in g.groupby("pam"):
        print(len(q),(q.bp_silent&q.bs_silent).sum(),q.bp.sum(),q.bs.sum(),q.passed.sum())
    print(g[g.passed][["root","cell","side","bp_gain","bs_gain"]].head(15))
    paths.to_csv("docs/49zzdc-paths.csv",index=False)
    g.to_csv("docs/49zzdc-cells.csv",index=False)
