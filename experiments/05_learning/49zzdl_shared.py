"""Fixed source rankings and full-distribution overlap for active PAM cells."""
from importlib import import_module
from itertools import combinations
import numpy as np
import pandas as pd

dk = import_module("49zzdk_active")


def collect():
    roots,ids,pre,post,w,ann = dk.graph()
    matrix = np.zeros((2,2,2,8,len(w)))
    for idx,c,t in dk.recordings():
        matrix[idx] = np.bincount(c,minlength=len(roots))[pre]*w
    edges = pd.DataFrame(dict(root=roots[ids[post]],source=roots[pre],weight=w,
                              cell=ann.cell_type.iloc[pre].fillna("untyped").to_numpy(),
                              side=ann.side.iloc[pre].fillna("untyped").to_numpy()))
    return edges,matrix


def audit(edges,matrix):
    with np.load("docs/49zzdk-replay.npz") as f:
        assert dk.audit(**dict(f)).tolist()==[720575940625568186]
        roots,x = f["roots"],f["x"]
        pd.testing.assert_frame_equal(dk.score(x,roots),pd.read_csv("docs/49zzdk-summary.csv"))
    assert not edges.duplicated(["root","source"]).any()
    assert (matrix*edges.weight.to_numpy()>=0).all()
    for j,root in enumerate(roots):
        np.testing.assert_allclose(matrix[...,edges.root.eq(root).to_numpy()].sum(-1),
                                   x[...,j,:].sum(-1),atol=1e-8,rtol=0)
    fixed,rows,pairs = {},[],[]
    for k,tag in enumerate(dk.TAGS):
        for i,run in enumerate(dk.RUNS):
            g = edges.copy()
            g["mean"] = matrix[k,i].mean((0,1))
            distributions = {}
            for root in roots:
                target = g[g.root==root]
                pos = target[target["mean"]>0].sort_values(["mean","source"],ascending=[False,True])
                neg = -target["mean"].clip(upper=0).sum()
                total = pos["mean"].sum()
                dist = pos.set_index("source")["mean"]/total
                distributions[root] = dist
                if k==i==0:
                    fixed[root] = pos.source.head(3).tolist()
                for rank,src in enumerate(fixed[root] or [None],1):
                    share = dist.get(src,0)
                    top = bool(len(pos) and src==pos.source.iloc[0])
                    rows.append([tag,run,root,total,neg,rank,src,share,top,top and share>=.5])
            for a,b in combinations(roots,2):
                u,v = distributions[a],distributions[b]
                overlap = np.minimum(*u.align(v,fill_value=0)).sum() if len(u) and len(v) else np.nan
                pairs.append([tag,run,a,b,overlap])
    return (pd.DataFrame(rows,columns="tag run root positive negative rank source share top passed".split()),
            pd.DataFrame(pairs,columns="tag run first second overlap".split()))


if __name__=="__main__":
    edges,matrix = collect()
    d,p = audit(edges,matrix)
    print("zero",d[d.positive==0].shape)
    ref = d.query("tag=='bp' and run=='dh'")
    print(ref.source.value_counts().head())
    print(d[d["rank"]==1].groupby(["root","source"]).agg(low=("share","min"),high=("share","max"),
          neg=("negative","mean"),pos=("positive","mean"),dominant=("passed","all")).reset_index().merge(
          edges,on=["root","source"]).to_string(index=False))
    print(p.groupby(["tag","run"]).overlap.agg(["min","median","max"]))
    ev = pd.read_csv("docs/49zzdj-events.csv")
    print(ev[ev.root==720575940625568186].groupby(["tag","panel","history"]).size())
    print(pd.read_csv("docs/49zzbp-pam.csv").query("root==720575940625568186").head(1))
    print("edges",len(edges))
    for k,g in [("edges",edges),("ranks",d),("pairs",p)]:
        g.to_csv(f"docs/49zzdl-{k}.csv",index=False)
    np.savez_compressed("docs/49zzdl-replay.npz",matrix=matrix)
