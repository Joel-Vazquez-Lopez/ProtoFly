"""Correct the distinction between modified KC edges and MBON outputs."""
from importlib import import_module
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

dx = import_module("49zzdx_afferents")
dy = import_module("49zzdy_boundary")
dz = import_module("49zzdz_cb0546")


def graph():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    with np.load("results/exp49j.npz") as f:
        targets = f["sources"]
    np.testing.assert_array_equal(np.sort(roots[targets]),np.sort(pd.read_csv("docs/49zzg-cells.csv").root))
    plastic = ann.cell_class.eq("Kenyon_Cell").to_numpy()[u]&np.isin(v,targets)
    assert plastic.sum()==15535 and (w[plastic]>0).all()
    fixed = (w!=0)&~plastic
    return roots,u[fixed],v[fixed],w[fixed],ann,targets


def collect():
    roots,u,v,w,ann,mb = graph()
    x = dx.counts(roots)
    with np.load("docs/49zzdx-replay.npz") as f:
        np.testing.assert_array_equal(x[...,np.searchsorted(roots,pd.read_csv("docs/49zzdx-nodes.csv").root)],f["x"])
    pi = np.searchsorted(roots,pd.read_csv("docs/49zzbp-pam.csv").root.unique())
    bn = import_module("49zzbn_balanced")
    stim = np.searchsorted(roots,np.concatenate([bn.subtype_roots(k) for k in dx.dk.PANELS]))
    end = np.isin(v,pi)
    sign,_,_ = dx.classify(x)
    eligible = ~np.isin(np.arange(len(roots)),np.r_[pi,stim])
    last = end&eligible[u]
    mids = np.unique(u[last])
    mask = np.isin(v,mids)
    mat = csr_matrix((w[mask],(np.searchsorted(mids,v[mask]),u[mask])),shape=(len(mids),len(roots)))
    net = (mat@x.reshape(-1,len(roots)).T).T.reshape(*x.shape[:-1],len(mids))
    first = mask&eligible[u]&(sign[u]!=0)&(u!=v)
    pre = np.unique(u[first])
    ids = np.unique(np.r_[pre,mids,pi,u[end]])
    n = pd.DataFrame(dict(root=roots[ids],cell=ann.cell_type.iloc[ids].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[ids].fillna("untyped").to_numpy(),mid=np.isin(ids,mids),
                          pam=np.isin(ids,pi),stimulated=np.isin(ids,stim),mb=np.isin(ids,mb)))
    e = pd.DataFrame(dict(source=roots[u[end]],target=roots[v[end]],weight=w[end]))
    a = pd.DataFrame(dict(source=roots[u[first]],relay=roots[v[first]],w1=w[first]))
    b = pd.DataFrame(dict(relay=roots[u[last]],target=roots[v[last]],w2=w[last]))
    return n,e,a,b,x[...,ids],net


def audit(n,e,a,b,x,net):
    pos = pd.Index(n.root)
    direct = pos.get_indexer(e.source)
    endpoints = pd.Index(n[n.pam].root)
    assert len(endpoints)==307 and direct.min()>=0 and e.target.isin(endpoints).all()
    aff = dx.classify(x)[0][direct]
    mat = csr_matrix((e.weight,(endpoints.get_indexer(e.target),direct)),shape=(307,len(n)))
    z = (mat@x.reshape(-1,len(n)).T).T.reshape(*x.shape[:-1],307)
    tsign = dx.classify(z,False)[0]
    hits = e[aff!=0]
    if len(hits):
        print("additional direct hits",hits.to_string(index=False))
    p = dy.audit(n,a,b,x,net)
    incomplete = p.relay.isin(n[n.mb].root)
    p["incomplete"] = incomplete
    p.loc[incomplete,"net"] = 0
    p.loc[incomplete,"joint"] = False
    p = p.sort_values(["joint","priority","gain","w2","source","relay","target"],
                      ascending=[False,False,False,False,True,True,True],ignore_index=True)
    return p,pd.DataFrame(dict(root=endpoints,net_sign=tsign))


if __name__=="__main__":
    n,e,a,b,x,net = collect()
    p,t = audit(n,e,a,b,x,net)
    print("direct",len(e),e.source.nunique(),e.target.nunique(),t.net_sign.value_counts())
    print("paths",len(p),p.priority.sum(),p.joint.sum(),p.incomplete.sum())
    print(p.head(3).to_string(index=False))
    for k,g in [("nodes",n),("edges",e),("first",a),("last",b),("paths",p),("targets",t)]:
        g.to_csv(f"docs/49zzeb-{k}.csv",index=False)
    np.savez_compressed("docs/49zzeb-replay.npz",x=x,net=net)
