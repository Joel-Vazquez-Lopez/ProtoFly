"""Distance-resolved taste contrasts with exact paired trial Gram matrices."""
from importlib import import_module

import numpy as np
import pandas as pd

eb = import_module("49zzeb_fixed")
eq = import_module("49zzeq_population")


def graph():
    roots,u,v,w,ann,_ = eb.graph()
    targets = pd.read_csv("docs/49zzbp-pam.csv").root.unique()
    stim = np.concatenate([import_module("49zzbn_balanced").subtype_roots(k) for k in eb.dx.dk.PANELS])
    dist = np.full(len(roots),-1)
    dist[np.isin(roots,targets)] = 0
    dist[np.isin(roots,stim)] = -2
    for hop in range(1,5):
        presynaptic = np.unique(u[dist[v]==hop-1])
        dist[presynaptic[dist[presynaptic]==-1]] = hop
    assert (dist==0).sum()==307 and (dist==-2).sum()==24
    return roots,u,v,w,ann,dist


def counts(roots):
    x = np.empty((2,2,2,8,len(roots),10),np.int16)
    late = np.empty(x.shape[:-1],np.int16)
    for ix,c,t in eb.dx.dk.recordings():
        m = t<9982
        x[ix] = np.bincount(c[m].astype(int)*10+(t[m]+18)//1000,minlength=len(roots)*10).reshape(-1,10)
        late[ix] = np.bincount(c[t>=1000],minlength=len(roots))
    diff = x[:,:,0]-x[:,:,1]
    direct,_ = eq.design()
    with np.load("docs/49zzep-replay.npz") as f:
        np.testing.assert_array_equal(diff[:,:,:,np.searchsorted(roots,f["ids"])],direct)
    return diff.reshape(32,len(roots),10),x.any(axis=(0,1,2,3,5)),eb.dx.classify(late)[0]


def gram(x):
    y = x.reshape(32,-1).astype(float)
    g = y@y.T
    assert np.array_equal(g,g.astype(np.int64))
    return g.astype(np.int64)


def collect():
    roots,_,_,_,ann,dist = graph()
    x,active,sign = counts(roots)
    cb = np.isin(roots,eq.ep.CB)
    matrices,rows = [],[]
    for hop in range(1,5):
        for exclude in [False,True]:
            m = (dist==hop)&(~cb if exclude else True)
            matrices.append(gram(x[:,m]))
            rows.append([hop,exclude,m.sum(),active[m].sum(),cb[m].sum(),sum(sign[m]!=0)])
    print("detectors",dist[cb],"all reliable",sum((sign!=0)&(dist!=-2)&(dist!=0)))
    return pd.DataFrame(rows,columns="hop exclude roots active detectors reliable".split()),np.stack(matrices),gram(x[:,cb])


def score(g):
    assert g.shape==(32,32) and np.array_equal(g,g.T)
    gr = g.reshape(2,2,8,2,2,8)
    scores = np.stack([gr[k,:,:,1-k,0,:].mean(-1) for k in [0,1]])
    win = scores>0
    passes = (scores.mean(-1)>0)&(win.sum(-1)>=7)&(win[:,:,::2].sum(-1)>=3)&(win[:,:,1::2].sum(-1)>=3)
    avg = gr.mean((1,4)).reshape(16,16)
    signs = 1.-2*((np.arange(256)[:,None]>>np.arange(8))&1)
    def norm(a):
        return np.maximum(0,(signs@a*signs).sum(1))
    den = np.sqrt(np.outer(norm(avg[:8,:8]),norm(avg[8:,8:])))
    dot = signs@avg[:8,8:]@signs.T
    perm = np.divide(dot,den,out=np.zeros_like(dot),where=den>0).ravel()
    return scores,passes,perm


def audit(groups,matrices,control):
    assert len(groups)==len(matrices)==8
    ctrl,passed,perm = score(control)
    assert passed.all()
    ref = pd.read_csv("docs/49zzeq-scores.csv").query("group=='CB0573'").sort_values(["held","run"])
    np.testing.assert_array_equal(ctrl.reshape(4,8),ref[list(map(str,range(8)))])
    scores,gates,perms = map(np.stack,zip(*(score(g) for g in matrices)))
    maximum = perms.max(0)
    d = groups.copy()
    d[["bp_dh","bp_dj","bs_dh","bs_dj"]] = (scores>0).sum(-1).reshape(8,4)
    d["cosine"] = perms[:,0]
    d["p"] = (maximum[None,:]>=perms[:,0,None]-1e-12).mean(1)
    d["sets"] = gates.sum((1,2))
    d["passed"] = (d.sets==4)&(d.p<=.05)
    return d


if __name__=="__main__":
    groups,matrices,control = collect()
    d = audit(groups,matrices,control)
    print(d.to_string(index=False))
    groups.to_csv("docs/49zzer-groups.csv",index=False)
    d.to_csv("docs/49zzer-summary.csv",index=False)
    np.savez_compressed("docs/49zzer-replay.npz",matrices=matrices,control=control)
