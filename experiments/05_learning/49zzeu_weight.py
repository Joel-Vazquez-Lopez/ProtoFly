"""Decompose coverage, edge multiplicity, weighting and synaptic pooling."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

er = import_module("49zzer_distance")


def collect():
    roots,u,v,w,ann,dist = er.graph()
    with np.load("docs/49zzet-replay.npz") as f:
        targets = f["ids"]
    m = (dist[u]==2)&~np.isin(roots[u],er.eq.ep.CB)&np.isin(roots[v],targets)
    e = pd.DataFrame(dict(source=roots[u[m]],target=roots[v[m]],weight=w[m]))
    meta = ann.loc[np.union1d(e.source,e.target),["cell_type","side"]].fillna("untyped").copy()
    meta.index.name = "root"
    return e,meta.reset_index()


def audit(e,meta):
    with np.load("docs/49zzes-replay.npz") as f:
        ids,x,responsive = f["ids"],f["diff"].astype(float),f["responsive"]
    with np.load("docs/49zzet-replay.npz") as f:
        targets,reference = f["ids"],f["matrices"][6]
    assert not e.duplicated(["source","target"]).any()
    src,dst = pd.Index(ids).get_indexer(e.source),pd.Index(targets).get_indexer(e.target)
    assert (dst>=0).all()
    m = src>=0
    use = src[m]
    w = e.weight.to_numpy(dtype=float)
    degree = np.bincount(use,minlength=len(ids))
    power = np.bincount(use,weights=w[m]**2,minlength=len(ids))
    incoming = np.bincount(dst,weights=w**2,minlength=len(targets))
    outpower = e.weight.astype(float).pow(2).groupby(e.source).transform("sum").to_numpy()
    source_labels = np.isin(ids,meta.root)
    assert np.array_equal(source_labels,degree>0)
    rows,details,perms = [],[],[]
    def measure(name,y,roots):
        values = y.reshape(32,-1)
        gram = values@values.T
        if name=="native":
            np.testing.assert_array_equal(gram,reference)
        scores,passes,p = er.score(gram)
        perms.append(p)
        energy = np.square(y).sum((0,2))
        share = energy/energy.sum()
        order = np.argsort(-share,kind="stable")[:10]
        for rank,i in enumerate(order,1):
            details.append([name,rank,roots[i],share[i]])
        rows.append([name,*(scores>0).sum(-1).ravel(),passes.sum(),p[0],share.max(),share[order].sum(),
                     share[responsive].sum() if roots is ids else np.nan])
    for name,q in [("benchmark",np.ones(len(ids))),("connected",degree>0),("copies",degree),("weighted",power)]:
        measure(name,x*np.sqrt(q)[None,:,None],ids)
    for name,weights in [("unit",np.sign(w)),("native",w),("target_norm",w/np.sqrt(incoming[dst])),
                         ("source_norm",w/np.sqrt(outpower))]:
        matrix = csr_matrix((weights[m],(dst[m],use)),shape=(len(targets),len(ids)))
        measure(name,np.stack([matrix@a for a in x]),targets)
    summary = pd.DataFrame(rows,columns="stage bp_dh bp_dj bs_dh bs_dj sets cosine largest top_ten responsive".split())
    maximum = np.max(perms,axis=0)
    summary["p"] = (maximum[None,:]>=summary.cosine.to_numpy()[:,None]-1e-12).mean(1)
    summary["passed"] = (summary.sets==4)&(summary.p<=.05)
    detail = pd.DataFrame(details,columns="stage rank root share".split()).merge(meta,on="root",how="left",validate="many_to_one")
    return summary,detail


if __name__=="__main__":
    e,m = collect()
    d,t = audit(e,m)
    print(d.to_string(index=False))
    print(t[t["rank"]==1].to_string(index=False))
    for k,g in [("edges",e),("nodes",m),("summary",d),("leaders",t)]:
        g.to_csv("docs/49zzeu-"+k+".csv",index=False)
