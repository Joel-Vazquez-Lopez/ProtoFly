"""Rest-state checks one step upstream of persistently silent PAM inputs."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter
from scipy.sparse import csr_matrix

fs = import_module("49zzfs_silence")


def sources():
    return pd.read_csv("docs/49zzfu-sources.csv").query("eligible")[["root","cell","side","targets"]].reset_index(drop=True)


def collect():
    roots,u,v,w,_,mb = import_module("49zzeb_fixed").graph()
    post = np.searchsorted(roots,sources().root)
    assert len(post)==377 and not np.isin(post,mb).any()
    np.testing.assert_array_equal(roots[post],sources().root)
    m = np.isin(v,post)
    e = pd.DataFrame(dict(source=roots[u[m]],target=roots[v[m]],weight=w[m]))
    pre = np.unique(u[m])
    lookup = np.full(len(roots),-1)
    lookup[pre] = np.arange(len(pre))
    events = []
    for i,c,t in fs.recordings():
        assert i==len(events) and not np.bincount(c,minlength=len(roots))[post].any()
        j = lookup[c]
        keep = (j>=0)&(t+19<10000)
        events.append(np.stack([j[keep],t[keep]],axis=1).astype(np.int32))
    return e,dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def replay_peaks(e,events,lengths):
    n = sources()
    pre = np.unique(e.source)
    i = pd.Index(n.root).get_indexer(e.target)
    j = np.searchsorted(pre,e.source)
    assert i.min()>=0 and lengths.sum()==len(events)
    mat = csr_matrix((.275*e.weight,(i,j)),shape=(len(n),len(pre)))
    assert mat.nnz==len(e)
    pos = mat.maximum(0)
    pos.eliminate_zeros()
    n["edges"] = np.diff(pos.indptr)
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    peaks = np.zeros((len(lengths),3,len(n)))
    for k,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        idx,t = ev.T
        spikes = csr_matrix((np.ones(len(t)),(idx,t)),shape=(len(pre),9981))
        for mode,weights in enumerate([pos,mat]):
            kicks = weights@spikes
            active = np.flatnonzero(np.diff(kicks.indptr))
            z = kicks[active].toarray()
            v = lfilter([(a-b)/3],[1,-a-b,a*b],z)
            peaks[k,mode,active] = np.maximum(0,v.max(1))
            if mode:
                peaks[k,2,active] = np.minimum(0,v.min(1))
            if k==0:
                row = abs(z).sum(1).argmax()
                syn = volt = 0.
                trace = []
                for kick in z[row]:
                    syn += kick
                    volt = a*volt+(a-b)*syn/3
                    syn *= b
                    trace.append(volt)
                np.testing.assert_allclose(v[row],trace,atol=1e-8,rtol=1e-9)
    assert (peaks[:,0]+1e-8>=peaks[:,1]).all()
    return peaks,n


def audit(e,events,lengths):
    assert len(lengths)==112
    peaks,n = replay_peaks(e,events,lengths)
    for index,name in enumerate(["positive","signed"]):
        q = fs.panels(peaks[:,index]>7)
        c = np.concatenate([q[k] for k in ["A_c","B_c","full_c"]]).reshape(6,8,-1)
        ctrl = np.concatenate([q[k] for k in ["A_d","B_d","full_d","omit"]])
        n[name+"_peak"] = peaks[:,index].max(0)
        n[name+"_hits"] = c.sum((0,1))
        n[name+"_controls"] = ctrl.sum(0)
        n[name+"_reliable"] = fs.reliable(c)
        n[name+"_selective"] = fs.reliable(c)&~ctrl.any(0)
    n["minimum"] = peaks[:,2].min(0)
    n["stage"] = np.select([n.edges==0,n.positive_peak==0,n.positive_peak<=7,n.signed_peak<=7],
                           ["no_edge","no_arrival","below","positive_only"],"signed")
    pam = pd.read_csv("docs/49zzfu-cells.csv").query("persistent")
    links = pd.read_csv("docs/49zzeb-edges.csv").query("weight>0")
    rows = []
    for label,q in n.groupby("stage"):
        targets = pam[pam.root.isin(links[links.source.isin(q.root)].target)]
        rows.append([label,len(q),len(targets),(targets.side=="left").sum(),(targets.side=="right").sum()])
    return n,pd.DataFrame(rows,columns="stage sources targets left right".split()),peaks


if __name__=="__main__":
    e,data = collect()
    n,s,peaks = audit(e,**data)
    print(s.to_string(index=False))
    print(n.filter(regex="reliable|selective").sum())
    print(n.nlargest(5,"signed_peak").to_string(index=False))
    for label,q in [("edges",e),("sources",n),("summary",s)]:
        q.to_csv("docs/49zzfv-"+label+".csv",index=False)
    np.savez_compressed("docs/49zzfv-replay.npz",**data)
    np.savez_compressed("docs/49zzfv-metrics.npz",peaks=peaks)
