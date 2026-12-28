"""Rest-state upper envelope of observed late positive arrivals by target."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter
from scipy.sparse import csr_matrix

eh = import_module("49zzeh_convergence")


def layout():
    pam = pd.read_csv("docs/49zzbp-pam.csv").drop_duplicates("root")[["root","side","cell"]].sort_values("root",ignore_index=True)
    e = pd.read_csv("docs/49zzeb-edges.csv").query("weight>0")
    ids = np.unique(e.source)
    pre,post = pd.Index(ids).get_indexer(e.source),pd.Index(pam.root).get_indexer(e.target)
    assert min(pre.min(),post.min())>=0 and len(pam)==307
    return pam,ids,csr_matrix((e.weight.to_numpy()*.275,(post,pre)),shape=(307,len(ids)))


def collect():
    _,ids,_ = layout()
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    lookup = np.full(len(roots),-1)
    idx = np.searchsorted(roots,ids)
    np.testing.assert_array_equal(roots[idx],ids)
    lookup[idx] = np.arange(len(ids))
    events = []
    for ix,c,t in eh.ef.ea.dz.dx.dk.recordings():
        assert np.ravel_multi_index(ix,(2,2,2,8))==len(events)
        j = lookup[c]
        m = (j>=0)&(t>=981)
        events.append(np.stack([j[m],t[m]],axis=1).astype(np.int16))
    return dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def audit(events,lengths):
    pam,ids,mat = layout()
    nodes = pd.read_csv("docs/49zzeb-nodes.csv")
    assert nodes.root.is_unique and np.isin(np.r_[ids,pam.root],nodes.root).all()
    with np.load("docs/49zzeb-replay.npz") as f:
        x = f["x"].reshape(64,-1)
    ref = x[:,pd.Index(nodes.root).get_indexer(ids)]
    actual = x[:,pd.Index(nodes.root).get_indexer(pam.root)]
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    peaks = []
    assert len(lengths)==64 and lengths.sum()==len(events)
    for i,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        j,t = ev.T
        np.testing.assert_array_equal(np.bincount(j[t>=1000],minlength=len(ids)),ref[i])
        k = t-981
        ok = k<9000
        kicks = mat@csr_matrix((np.ones(ok.sum()),(j[ok],k[ok])),shape=(len(ids),9000))
        peaks.append(lfilter([(a-b)/3],[1,-a-b,a*b],kicks.toarray()).max(1))
    peak = np.stack(peaks)
    labels = eh.ef.schedule().iloc[:,:4]
    check = pd.read_csv("docs/49zzeh-trials.csv").query("mode=='positive'")
    check = labels.merge(check,on=list(labels.columns)).pivot(index=list(labels.columns),columns="root",values="gap")
    np.testing.assert_allclose(7-peak[:,pd.Index(pam.root).get_indexer(check.columns)],
                               check.loc[pd.MultiIndex.from_frame(labels)],atol=1e-6,rtol=0)
    def reliable(z):
        return (z.sum(1)>=7)&(z[:,::2].sum(1)>=3)&(z[:,1::2].sum(1)>=3)
    c,d = peak.reshape(4,2,8,-1).transpose(1,0,2,3)
    ac,ad = actual.reshape(4,2,8,-1).transpose(1,0,2,3)
    pam["edges"] = np.diff(mat.indptr)
    pam["no_arrivals"] = c.max((0,1))==0
    pam["possible"] = c.max((0,1))>7
    pam["reliable"] = reliable(c>7).all(0)
    pam["both"] = pam.reliable&reliable(d>7).all(0)
    pam["selective"] = pam.reliable&reliable(d<=7).all(0)
    pam["actual"] = ac.max((0,1))>0
    pam["actual_selective"] = (reliable(ac>0)&reliable(ad==0)).all(0)
    pam["min_advantage"] = (c-d).mean(1).min(0)
    pam["gap"] = 7-np.median(c,axis=1).min(0)
    pam["candidate"] = (peak.max(0)<=7)&(pam.min_advantage>=.1)&reliable(c>d).all(0)
    return pam,peak


if __name__=="__main__":
    data = collect()
    p,peak = audit(**data)
    print(p.drop(columns="root").assign(no_edges=p.edges==0).groupby("side").sum(numeric_only=True).to_string())
    print(p[p.candidate|p.selective].sort_values(["gap","root"]).head(6).to_string(index=False))
    p.to_csv("docs/49zzei-summary.csv",index=False)
    np.savez_compressed("docs/49zzei-replay.npz",**data)
