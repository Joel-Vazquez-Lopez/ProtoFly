"""Reconcile previously omitted MBON outputs in CB0546 and active PAM records."""
from importlib import import_module
import numpy as np
import pandas as pd

eb = import_module("49zzeb_fixed")
dk,dz = eb.dx.dk,eb.dz


def collect():
    roots,u,v,w,ann,mb = eb.graph()
    m = (roots[v]==dz.ROOT)&np.isin(u,mb)
    assert roots[u[m]].tolist()==[720575940624117245] and w[m].tolist()==[-44]
    e = pd.read_csv("docs/49zzeb-edges.csv")
    active = np.unique(pd.read_csv("docs/49zzdl-edges.csv").root)
    omitted = e[e.target.isin(active)&e.source.isin(roots[mb])].reset_index(drop=True)
    ids = np.unique(np.r_[omitted.source,roots[u[m]]])
    x = np.zeros((2,2,2,8,len(ids),10),int)
    index = np.searchsorted(roots,ids)
    ticks = []
    for ix,c,t in dk.recordings():
        k = pd.Index(index).get_indexer(c)
        hit = k>=0
        np.add.at(x[ix],(k[hit],t[hit]//1000),1)
        ticks.append(t[c==u[m][0]])
    return omitted,dict(x=x,ids=ids,extra=np.concatenate(ticks),lengths=np.array(list(map(len,ticks))))


def audit(omitted,x,ids,extra,lengths):
    old = pd.read_csv("docs/49zzdz-edges.csv")
    edges = pd.concat([old,pd.DataFrame([dict(source=720575940624117245,weight=-44,cell="MBON01",side="right")])],ignore_index=True)
    with np.load("docs/49zzdz-replay.npz") as f:
        d = dict(f)
    ev = np.split(d["events"],np.cumsum(d["lengths"])[:-1])
    add = np.split(extra,np.cumsum(lengths)[:-1])
    assert len(ev)==len(add)==64
    merged = [np.vstack([v,np.column_stack([np.full(len(a),len(old),int),a])]) for v,a in zip(ev,add)]
    d["events"] = np.concatenate(merged)
    d["lengths"] += lengths
    late = x[...,np.searchsorted(ids,720575940624117245),1:].sum(-1)
    d["counts"] = np.concatenate([d["counts"],late[...,None]],axis=-1)
    result = dz.audit(edges,**d,archive="49zzeb")
    old_result = pd.read_csv("docs/49zzdz-results.csv")
    assert result.crossed.eq(old_result.crossed).all()
    np.testing.assert_array_equal(result.negative-old_result.negative,-44*np.repeat(late.ravel(),3))
    with np.load("docs/49zzdk-replay.npz") as f:
        z,targets = f["x"],f["roots"]
    assert (omitted.weight<0).all()
    for r in omitted.itertuples():
        z[...,np.searchsorted(targets,r.target),:] += x[...,np.searchsorted(ids,r.source),:]*r.weight
    e = pd.read_csv("docs/49zzeb-edges.csv")
    n = pd.read_csv("docs/49zzeb-nodes.csv")
    with np.load("docs/49zzeb-replay.npz") as f:
        original = f["x"]
    for i,root in enumerate(targets):
        g = e[e.target==root]
        np.testing.assert_array_equal(z[...,i,1:].sum(-1),original[...,pd.Index(n.root).get_indexer(g.source)]@g.weight.to_numpy())
    return result,dk.score(z,targets)


if __name__=="__main__":
    e,a = collect()
    r,s = audit(e,**a)
    print(e)
    print("extra",len(a["extra"]),a["lengths"].max())
    print(r[r["mode"]=="signed"].groupby(["tag","run","panel"])[["gap","negative"]].agg(["min","mean"]))
    print(s.groupby(["tag","run"])[["consistent","passed"]].sum())
    print(s.groupby(["root","start","direction"])[["consistent","passed"]].all().sum())
    for key,g in [("added",e),("relay",r),("active",s)]:
        g.to_csv(f"docs/49zzeb-{key}.csv",index=False)
    np.savez_compressed("docs/49zzeb-extra.npz",**a)
