"""Direct outputs of the two CB0573 detectors."""
from importlib import import_module
import numpy as np
import pandas as pd


def collect():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    bp = import_module("49zzbp_specificity")
    cb = np.searchsorted(roots,bp.cb)
    np.testing.assert_array_equal(roots[cb],bp.cb)
    pam = np.searchsorted(roots,pd.read_csv("docs/49zzbp-pam.csv").root.unique())
    assert len(pam)==307
    excluded = np.r_[cb,*[np.searchsorted(roots,bp.bn.subtype_roots(k)) for k in bp.types]]
    keep = np.isin(u,cb)&(w!=0)
    pre,post = u[keep],v[keep]
    d = pd.DataFrame(dict(source=roots[pre],origin=ann.side.to_numpy()[pre],target=roots[post],
                          cell=ann.cell_type.to_numpy()[post],side=ann.side.to_numpy()[post],weight=w[keep],
                          eligible=~np.isin(post,excluded),pam=np.isin(post,pam)))
    mask = np.isin(v,pam)&np.isin(u,post)&(w!=0)
    with np.load("results/exp49j.npz") as f:
        mask &= ~np.isin(u,f["sources"])
    for name,m in [("links",mask),("positive",mask&(w>0))]:
        d[name] = np.bincount(u[m],minlength=len(roots))[post]
    for tag in ["bp","bs"]:
        contacts = pd.read_csv(f"docs/49zz{tag}-contacts.csv").set_index(["panel","history"])
        for panel in bp.types:
            for h in range(8):
                with np.load(f"results/exp49zz{tag}_{panel}_{h}.npz") as r:
                    x = r["whole"][0].astype(int)
                np.testing.assert_array_equal(x[cb],contacts.loc[(panel,h),["left","right"]].to_numpy())
                d[f"{tag}_{panel}_{h}"] = x[post]
    return d


def score(d):
    g = d.copy()
    for tag in ["bp","bs"]:
        a,b = [g[[f"{tag}_{panel}_{h}" for h in range(8)]].to_numpy() for panel in ["LB3c","LB3d"]]
        z = a-b
        g[tag] = (z.mean(1)>=1)&((z>0).sum(1)>=7)&((z[:,::2]>0).sum(1)>=3)&((z[:,1::2]>0).sum(1)>=3)
    g["pass_both"] = g.bp&g.bs&g.eligible
    g["route"] = (g.weight>0)&(g.positive>0)&g.eligible
    return g


if __name__=="__main__":
    d = score(collect())
    for name,g in [*d.groupby("origin"),("unique",d)]:
        print(name,len(g),g.target.nunique())
        for col in ["eligible","pam","pass_both","route"]:
            print(col,g[g[col]].target.nunique())
    print(d[d.pass_both][["origin","target","cell","side","weight","links","positive"]].head(15))
    print("both",d[d.pass_both&d.route].target.nunique())
    d.to_csv("docs/49zzcv-targets.csv",index=False)
