"""Late signed sensory contrasts at direct PAM afferents."""
from importlib import import_module
import numpy as np
import pandas as pd

dk = import_module("49zzdk_active")


def graph():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    with np.load("results/exp49j.npz") as f:
        keep = (w!=0)&~np.isin(u,f["sources"])
    pam = pd.read_csv("docs/49zzbp-pam.csv").root.unique()
    pi = np.searchsorted(roots,pam)
    np.testing.assert_array_equal(roots[pi],pam)
    bn = import_module("49zzbn_balanced")
    stim = np.searchsorted(roots,np.concatenate([bn.subtype_roots(k) for k in dk.PANELS]))
    return roots,u[keep],v[keep],w[keep],ann,pi,stim


def counts(roots):
    x = np.empty((2,2,2,8,len(roots)),dtype=np.int32)
    for idx,c,t in dk.recordings():
        k,i,j,h = idx
        x[idx] = np.bincount(c[t>=1000],minlength=len(roots))
        if i==0:
            with np.load(f"results/exp49zz{dk.TAGS[k]}_{dk.PANELS[j]}_{h}.npz") as r:
                np.testing.assert_array_equal(x[idx],r["whole"][0])
    return x


def classify(x,spikes=True):
    diff = x[:,:,0]-x[:,:,1]
    noise = np.abs(x[:,0]-x[:,1]).mean((1,2))
    mean = diff.mean(2)
    result = np.zeros(x.shape[-1],int)
    for sign in [1,-1]:
        ok = sign*diff>0
        win = (ok.sum(2)>=7)&(ok[:,:,::2].sum(2)>=3)&(ok[:,:,1::2].sum(2)>=3)
        win &= (sign*mean>noise[:,None])
        if spikes:
            win &= sign*mean>=1
        result[win.all((0,1))] = sign
    return result,mean,noise


def collect():
    roots,u,v,w,ann,pi,stim = graph()
    x = counts(roots)
    m = np.isin(v,pi)
    pre,post,weight = u[m],v[m],w[m]
    ids = np.unique(np.r_[pre,pi])
    nodes = pd.DataFrame(dict(root=roots[ids],cell=ann.cell_type.iloc[ids].fillna("untyped").to_numpy(),
                              side=ann.side.iloc[ids].fillna("untyped").to_numpy(),pam=np.isin(ids,pi),
                              stimulated=np.isin(ids,stim)))
    edges = pd.DataFrame(dict(source=roots[pre],target=roots[post],weight=weight))
    return nodes,edges,x[...,ids]


def audit(nodes,edges,x):
    ids = pd.Index(nodes.root)
    assert ids.is_unique and nodes.pam.sum()==307 and not edges.duplicated(["source","target"]).any()
    assert x.shape==(2,2,2,8,len(ids))
    pre = ids.get_indexer(edges.source)
    pam = pd.Index(nodes[nodes.pam].root)
    post = pam.get_indexer(edges.target)
    assert min(pre.min(),post.min())>=0
    net = np.zeros((*x.shape[:-1],len(pam)))
    for idx in np.ndindex(*x.shape[:-1]):
        np.add.at(net[idx],post,x[idx][pre]*edges.weight.to_numpy())
    with np.load("docs/49zzdk-replay.npz") as f:
        np.testing.assert_allclose(net[...,pam.get_indexer(f["roots"])],f["x"][...,1:].sum(-1),atol=1e-8,rtol=0)
    sign,mean,noise = classify(x)
    target,_,_ = classify(net,False)
    e = edges.copy()
    e["source_sign"] = sign[pre]
    e["direction"] = sign[pre]*np.sign(e.weight.to_numpy()).astype(int)
    e["net_sign"] = target[post]
    e["minimum_gain"] = (mean[...,pre]*e.weight.to_numpy()*e.direction.to_numpy()).min((0,1))
    e["cell"] = nodes.cell.to_numpy()[pre]
    e["stimulated"] = nodes.stimulated.to_numpy()[pre]
    e["pam_source"] = nodes.pam.to_numpy()[pre]
    e["target_side"] = nodes.side.to_numpy()[ids.get_indexer(e.target)]
    hits = e[e.direction!=0].sort_values(["minimum_gain","source","target"],ascending=[False,True,True],ignore_index=True)
    return hits,pd.DataFrame(dict(root=pam,net_sign=target))


if __name__=="__main__":
    n,e,x = collect()
    hits,targets = audit(n,e,x)
    print("sources",e.source.nunique(),"edges",len(e),"targets",e.target.nunique())
    print(hits.head(20).to_string(index=False))
    print(hits.groupby(["direction","target_side"]).agg(n=("source","size"),inputs=("source","nunique"),targets=("target","nunique")))
    print(targets.net_sign.value_counts())
    for k,g in [("nodes",n),("edges",e),("hits",hits),("targets",targets)]:
        g.to_csv(f"docs/49zzdx-{k}.csv",index=False)
    np.savez_compressed("docs/49zzdx-replay.npz",x=x)
