"""Leading source activity and within-hemisphere input overlap."""
from importlib import import_module
import numpy as np
import pandas as pd

dl = import_module("49zzdl_shared")
dk = dl.dk


def collect():
    ranks = pd.read_csv("docs/49zzdl-ranks.csv")
    sources = np.unique(ranks.loc[ranks["rank"]==1,"source"])
    assert len(sources)==4
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    ids = np.searchsorted(roots,sources)
    np.testing.assert_array_equal(roots[ids],sources)
    x = np.zeros((2,2,2,8,4,10),int)
    for idx,c,t in dk.recordings():
        k = pd.Index(ids).get_indexer(c)
        np.add.at(x[idx],(k[k>=0],t[k>=0]//1000),1)
    bn = import_module("49zzbn_balanced")
    groups = {k:bn.subtype_roots(k) for k in dk.PANELS}
    groups["CB0573"] = import_module("49zzdi_onset").CB
    rows = []
    m = np.isin(v,ids)
    for label,selected in groups.items():
        for target in ids:
            weights = w[m][(v[m]==target)&np.isin(roots[u[m]],selected)]
            rows.append([label,roots[target],weights.clip(min=0).sum(),weights.clip(max=0).sum()])
    return x,sources,pd.DataFrame(rows,columns="group root positive negative".split())


def audit(x,sources):
    edges = pd.read_csv("docs/49zzdl-edges.csv")
    with np.load("docs/49zzdl-replay.npz") as f:
        matrix = f["matrix"]
    ranks,pairs = dl.audit(edges,matrix)
    pd.testing.assert_frame_equal(ranks,pd.read_csv("docs/49zzdl-ranks.csv"))
    pd.testing.assert_frame_equal(pairs,pd.read_csv("docs/49zzdl-pairs.csv"))
    for j,source in enumerate(sources):
        mask = edges.source==source
        assert mask.any()
        np.testing.assert_array_equal(matrix[...,mask],x[...,j,:].sum(-1,keepdims=True)*edges.weight[mask].to_numpy())
    summary = dk.score(x,sources)
    summary["passed"] &= summary["mean"]>=1
    sides = pd.read_csv("docs/49zzbp-pam.csv").drop_duplicates("root").set_index("root").side
    assert pairs["first"].isin(sides.index).all() and pairs.second.isin(sides.index).all()
    pairs["same"] = pairs["first"].map(sides)==pairs.second.map(sides)
    med = pairs.groupby(["tag","run","same"]).overlap.median().unstack()
    med.columns = ["opposite","same"]
    med["difference"] = med.same-med.opposite
    lead = ranks.query("tag=='bp' and run=='dh' and rank==1").merge(edges,on=["source","root"])
    lead["target_side"] = lead.root.map(sides)
    return summary,med.reset_index(),lead


if __name__=="__main__":
    x,sources,links = collect()
    d,med,lead = audit(x,sources)
    print(lead[["root","target_side","source","cell","side"]].to_string(index=False))
    print(med)
    print(links)
    print(d.groupby(["root","start","direction"]).passed.sum().value_counts())
    print(d[d.start==-1].query("direction==1").to_string(index=False))
    print(x.sum(-1).mean((0,1,2,3)),x.sum(-1).min((0,1,2,3)))
    for k,g in [("links",links),("summary",d),("overlap",med)]:
        g.to_csv(f"docs/49zzdm-{k}.csv",index=False)
    np.savez_compressed("docs/49zzdm-replay.npz",x=x,sources=sources)
