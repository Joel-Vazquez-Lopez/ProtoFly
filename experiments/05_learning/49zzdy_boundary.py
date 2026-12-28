"""Two-edge boundary of reproducible late taste responses."""
from importlib import import_module
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

dx = import_module("49zzdx_afferents")


def collect():
    roots,u,v,w,ann,pi,stim = dx.graph()
    x = dx.counts(roots)
    with np.load("docs/49zzdx-replay.npz") as f:
        ids = np.searchsorted(roots,pd.read_csv("docs/49zzdx-nodes.csv").root)
        np.testing.assert_array_equal(x[...,ids],f["x"])
    sign,_,_ = dx.classify(x)
    end = np.isin(v,pi)
    assert not sign[u[end]].any()
    eligible = ~np.isin(np.arange(len(roots)),np.r_[pi,stim])
    last = end&eligible[u]
    mids = np.unique(u[last])
    mask = np.isin(v,mids)
    graph = csr_matrix((w[mask],(np.searchsorted(mids,v[mask]),u[mask])),shape=(len(mids),len(roots)))
    net = (graph@x.reshape(-1,len(roots)).T).T.reshape(*x.shape[:-1],len(mids))
    first = mask&eligible[u]&(sign[u]!=0)&(u!=v)
    pre = np.unique(u[first])
    a = pd.DataFrame(dict(source=roots[u[first]],relay=roots[v[first]],w1=w[first]))
    b = pd.DataFrame(dict(relay=roots[u[last]],target=roots[v[last]],w2=w[last]))
    ids = np.union1d(pre,mids)
    n = pd.DataFrame(dict(root=roots[ids],cell=ann.cell_type.iloc[ids].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[ids].fillna("untyped").to_numpy(),mid=np.isin(ids,mids)))
    print("eligible responders",np.sum(eligible&(sign!=0)),"sources",len(pre),"relays",len(mids))
    return n,a,b,x[...,ids],net


def audit(n,a,b,x,net):
    sign,mean,_ = dx.classify(x)
    direction,_,_ = dx.classify(net,False)
    mids = pd.Index(n[n.mid].root)
    ids = pd.Index(n.root)
    assert not sign[n.mid].any() and np.array_equal(np.unique(b.relay),mids)
    p = a.merge(b,on="relay")
    source = ids.get_indexer(p.source)
    relay = mids.get_indexer(p.relay)
    assert (source>=0).all() and (relay>=0).all() and (sign[source]!=0).all()
    p["source_cell"] = n.cell.to_numpy()[source]
    p["relay_cell"] = n.cell.to_numpy()[ids.get_indexer(p.relay)]
    pam = pd.read_csv("docs/49zzbp-pam.csv").drop_duplicates("root").set_index("root")
    p["target_cell"] = p.target.map(pam.cell)
    p["target_side"] = p.target.map(pam.side)
    p["source_sign"] = sign[source]
    p["relay_prediction"] = p.source_sign*np.sign(p.w1)
    p["target_prediction"] = p.relay_prediction*np.sign(p.w2)
    p["net"] = direction[relay]
    p["silent"] = x[...,ids.get_indexer(p.relay)].sum((0,1,2,3))==0
    p["gain"] = (mean[...,source]*sign[source]*np.abs(p.w1.to_numpy())).min((0,1))
    p["priority"] = (p.w1>0)&(p.w2>0)&(p.source_sign==1)
    p["joint"] = p.priority&(p.net==1)
    return p.sort_values(["joint","priority","gain","w2","source","relay","target"],
                         ascending=[False,False,False,False,True,True,True],ignore_index=True)


if __name__=="__main__":
    n,a,b,x,net = collect()
    p = audit(n,a,b,x,net)
    print(p.head(8).to_string(index=False))
    for k,g in p.groupby("target_prediction"):
        print(k,len(g),g.source.nunique(),g.relay.nunique(),g[g.silent].relay.nunique(),
              g[g.net==g.relay_prediction].relay.nunique(),g.groupby("target_side").target.nunique())
    print("priority",p.priority.sum(),"joint",p.joint.sum())
    for k,g in [("nodes",n),("first",a),("last",b),("paths",p)]:
        g.to_csv(f"docs/49zzdy-{k}.csv",index=False)
    np.savez_compressed("docs/49zzdy-replay.npz",x=x,net=net)
