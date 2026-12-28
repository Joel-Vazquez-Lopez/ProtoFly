"""Excitatory arrivals from rest and measured PAM output."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter
from scipy.sparse import csr_matrix

ei = import_module("49zzei_population")
fj = import_module("49zzfj_matched")
fd = import_module("49zzfd_sources")


def recordings():
    for ix,c,t in fj.recordings():
        yield np.ravel_multi_index(ix,(16,2,2)),c,t
    for k,p,h,c,t in fd.recordings():
        if k>=4:
            yield 64+((k-4)*8+h)*3+p,c,t


def collect():
    pam,ids,_ = ei.layout()
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    lookup = np.full(len(roots),-1)
    idx = np.searchsorted(roots,ids)
    np.testing.assert_array_equal(roots[idx],ids)
    lookup[idx] = np.arange(len(ids))
    post = np.searchsorted(roots,pam.root)
    np.testing.assert_array_equal(roots[post],pam.root)
    actual = []
    events = []
    for i,c,t in recordings():
        assert i==len(events) and (t>=0).all() and (t<10000).all()
        actual.append(np.bincount(c,minlength=len(roots))[post])
        j = lookup[c]
        m = (j>=0)&(t+19<10000)
        events.append(np.stack([j[m],t[m]],axis=1).astype(np.int32))
    return dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))),actual=np.array(actual))


def reliable(x):
    return ((x.sum(1)>=7)&(x[:,::2].sum(1)>=3)&(x[:,1::2].sum(1)>=3)).all(0)


def panels(x):
    a = x[:64].reshape(16,2,2,-1)
    b = x[64:].reshape(16,3,-1)
    return dict(A_c=a[:,0,0],A_d=a[:,0,1],B_c=a[:,1,0],B_d=a[:,1,1],
                full_c=b[:,0],full_d=b[:,1],omit=b[:,2])


def audit(events,lengths,actual):
    pam,ids,mat = ei.layout()
    assert len(lengths)==112 and lengths.sum()==len(events) and actual.shape==(112,307)
    ref = pd.read_csv("docs/49zzfq-scores.csv").query("scope=='root' and window=='full'")
    ref = ref.set_index(ref.label.astype('int64')).loc[pam.root]
    np.testing.assert_array_equal(actual[:64].reshape(32,2,-1).sum(0),ref[["LB3c","LB3d"]].to_numpy().T)
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    peaks,drive = [],[]
    for k,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        j,t = ev.T
        kicks = mat@csr_matrix((np.ones(len(t)),(j,t)),shape=(len(ids),9981))
        total = np.asarray(kicks.sum(1)).ravel()
        np.testing.assert_allclose(total,mat@np.bincount(j,minlength=len(ids)))
        drive.append(total)
        active = np.flatnonzero(total)
        z = kicks[active].toarray()
        v = lfilter([(a-b)/3],[1,-a-b,a*b],z)
        if k==0:
            row = z.sum(1).argmax()
            syn = volt = 0.
            trace = []
            for kick in z[row]:
                syn += kick
                volt = a*volt+(a-b)*syn/3
                syn *= b
                trace.append(volt)
            np.testing.assert_allclose(v[row],trace,atol=1e-8,rtol=1e-9)
        peak = np.zeros(307)
        peak[active] = v.max(1)
        peaks.append(peak)
    return summarize(pam,mat,np.array(peaks),np.array(drive),actual)


def summarize(pam,mat,peak,drive,actual):
    assert np.array_equal(peak>0,drive>0)
    pam["edges"] = np.diff(mat.indptr)
    pam["silent"] = ~actual[:64].any(0)
    out = []
    for name,x in [("input",drive>0),("cross",peak>7),("fire",actual>0)]:
        q = panels(x)
        pos = np.concatenate([q[k] for k in ["A_c","B_c","full_c"]]).reshape(6,8,-1)
        neg = np.concatenate([q[k] for k in ["A_d","B_d","full_d","omit"]])
        pam[name+"_reliable"] = reliable(pos)
        pam[name+"_selective"] = reliable(pos)&~neg.any(0)
        for group,y in q.items():
            pam[name+"_"+group] = y.sum(0)
    for label,groups in dict(subset=["A_c","A_d","B_c","B_d"],subset_c=["A_c","B_c"],
                             full_c=["full_c"],full_d=["full_d"],omit=["omit"]).items():
        def any_group(x):
            q = panels(x)
            return np.concatenate([q[g] for g in groups]).any(0)
        stage = np.select([pam.edges==0,~any_group(drive>0),~any_group(peak>7)],
                          ["no_edge","no_arrival","below"],"cross")
        pam[label] = stage
        for side in ["left","right"]:
            m = (pam.side==side)&pam.silent
            out.append([label,side,m.sum(),*[(m&(stage==s)).sum() for s in ["no_edge","no_arrival","below","cross"]],
                        (m&any_group(actual>0)).sum()])
    s = pd.DataFrame(out,columns="group side silent no_edge no_arrival below cross fired".split())
    return pam,s,dict(peak=peak,drive=drive,actual=actual)


if __name__=="__main__":
    data = collect()
    d,s,metrics = audit(**data)
    print(s.to_string(index=False))
    print(d.filter(regex="reliable|selective").sum())
    d.to_csv("docs/49zzfs-cells.csv",index=False)
    s.to_csv("docs/49zzfs-summary.csv",index=False)
    np.savez_compressed("docs/49zzfs-replay.npz",**data)
    np.savez_compressed("docs/49zzfs-metrics.npz",**metrics)
