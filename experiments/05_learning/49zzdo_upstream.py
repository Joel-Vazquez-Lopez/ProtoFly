"""Fixed incoming edges at the four leading PAM sources before contact."""
from importlib import import_module
import numpy as np
import pandas as pd

dn = import_module("49zzdn_before")


def recordings(roots):
    ref = pd.read_csv("docs/49zzdn-events.csv").query("panel=='before'")
    ids = np.searchsorted(roots,dn.targets())
    samples = []
    for tag in ["bp","bs"]:
        for h in range(8):
            with np.load(f"results/exp49zzdn_49zz{tag}_LB3c_{h}.npz") as r:
                assert r["walk_ms"]>=500 and r["times"].min()>=-5000 and r["times"].max()<0
                x = np.bincount(r["cells"],minlength=len(roots))
            g = ref[(ref.tag==tag)&(ref.history==h)]
            np.testing.assert_array_equal(x[ids],g.root.value_counts().reindex(roots[ids],fill_value=0))
            samples.append(x)
    return np.stack(samples)


def collect():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    ids = np.searchsorted(roots,dn.targets()[:4])
    np.testing.assert_array_equal(roots[ids],dn.targets()[:4])
    with np.load("results/exp49j.npz") as f:
        keep = np.isin(v,ids)&(w!=0)&~np.isin(u,f["sources"])
    pre,post = u[keep],v[keep]
    back = np.isin(u,ids)&(w>0)
    reverse = set(zip(u[back],v[back]))
    d = pd.DataFrame(dict(root=roots[post],source=roots[pre],weight=w[keep],
                          cell=ann.cell_type.iloc[pre].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[pre].fillna("untyped").to_numpy(),
                          back=[(a,b) in reverse for a,b in zip(post,pre)]))
    x = recordings(roots)
    for i in range(16):
        d[f"n{i}"] = x[i,pre]
    return d


def audit(d):
    assert not d.duplicated(["root","source"]).any()
    assert set(d.root)==set(dn.targets()[:4])
    rows = []
    for root,g in d.groupby("root"):
        q = g.copy()
        for i,tag in enumerate(["bp","bs"]):
            q["amount"] = q.weight*q[[f"n{j}" for j in range(8*i,8*i+8)]].mean(axis=1)
            pos = q.amount.clip(lower=0)
            total = pos.sum()
            assert total>0
            neg = -q.amount.clip(upper=0).sum()
            other = pos[q.source.isin(d.root)].sum()/total
            ranked = q[q.amount>0].sort_values(["amount","source"],ascending=[False,True])
            if not i:
                top = ranked.head(3).index
            for rank,k in enumerate(top,1):
                a = q.loc[k]
                share = pos[k]/total
                rows.append([root,tag,total,neg,other,rank,a.source,a.cell,a.side,a.weight,a.back,
                             share,k==ranked.index[0] and share>=.5])
    return pd.DataFrame(rows,columns="root tag positive negative within rank source cell side weight back share dominant".split())


if __name__=="__main__":
    d = collect()
    s = audit(d)
    print(s.to_string(index=False))
    print("self",sum(d.root==d.source),"reciprocal",sum(d.back&(d.weight>0)),len(d))
    d.to_csv("docs/49zzdo-inputs.csv",index=False)
    s.to_csv("docs/49zzdo-summary.csv",index=False)
