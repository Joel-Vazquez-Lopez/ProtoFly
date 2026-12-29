"""Signed arrival screen for right LHAD1b5."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter

gd = import_module("49zzgd_boundary")
fs = gd.fs
ROOT = 720575940624282367


def collect(targets):
    roots,u,v,w,ann,mb = import_module("49zzeb_fixed").graph()
    post = pd.Index(roots).get_indexer(targets)
    assert min(post)>=0 and not np.isin(post,mb).any()
    m = np.isin(v,post)
    pre = np.unique(u[m])
    e = pd.DataFrame(dict(source=roots[u[m]],target=roots[v[m]],weight=w[m],
                          cell=ann.cell_type.iloc[u[m]].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[u[m]].fillna("untyped").to_numpy()))
    idx = np.union1d(pre,post)
    lookup = np.full(len(roots),-1)
    lookup[idx] = np.arange(len(idx))
    ev = []
    for i,c,t in fs.recordings():
        assert i==len(ev)
        j = lookup[c]
        keep = (j>=0)&(t+19<10000)
        ev.append(np.stack([j[keep],t[keep]],axis=1).astype(np.int32))
    return e,dict(ids=roots[idx],events=np.concatenate(ev),lengths=np.array(list(map(len,ev))))


def split(events,lengths):
    assert len(lengths)==112 and lengths.sum()==len(events)
    return np.split(events,np.cumsum(lengths)[:-1])


def score(x):
    y = gd.contrasts(x)
    s = pd.DataFrame(dict(increase=gd.gates(y),decrease=gd.gates(-y),active=(x!=0).sum(0)))
    for k,v in zip(["A0","A1","B0","B1","full0","full1","omit0","omit1"],y,strict=True):
        s[k+"_mean"] = v.mean(0)
        s[k+"_wins"] = (v>0).sum(0)
        s[k+"_ties"] = (v==0).sum(0)
    return s


def audit(e,ids,events,lengths):
    assert (e.target==ROOT).all() and e.source.is_unique
    np.testing.assert_array_equal(ids,np.union1d(e.source,[ROOT]))
    _,pre,_ = fs.ei.layout()
    src = pd.Index(pre).get_loc(ROOT)
    out = pd.Index(ids).get_loc(ROOT)
    with np.load("docs/49zzfs-replay.npz") as f:
        ref = split(f["events"],f["lengths"])
    j = np.searchsorted(ids,e.source)
    w = np.zeros(len(ids))
    w[j] = e.weight
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    rows,totals = [],[]
    for ev,r in zip(split(events,lengths),ref,strict=True):
        c,t = ev.T
        np.testing.assert_array_equal(t[c==out],r[r[:,0]==src,1])
        x = np.bincount(c,minlength=len(ids))*w
        rows.append(x[j])
        peaks = []
        for weights in [w.clip(min=0),w]:
            z = np.bincount(t,weights=.275*weights[c],minlength=9981)
            np.testing.assert_allclose(z.sum(),.275*weights[j]@np.bincount(c,minlength=len(ids))[j])
            v = lfilter([(a-b)/3],[1,-a-b,a*b],z)
            if len(rows)==1:
                g = voltage = 0.
                trace = []
                for kick in z:
                    g += kick
                    voltage = a*voltage+(a-b)*g/3
                    g *= b
                    trace.append(voltage)
                np.testing.assert_allclose(v,trace,atol=1e-8)
            peaks.append(max(0,v.max()))
        totals.append([x.clip(min=0).sum(),x.clip(max=0).sum(),x.sum(),*peaks,(c==out).sum()])
    s = pd.concat([e,score(np.array(rows))],axis=1)
    q = pd.DataFrame(totals,columns="excitation inhibition total positive_peak signed_peak output".split())
    np.testing.assert_array_equal(np.sum(rows,axis=1),q.total)
    summary = score(q.to_numpy())
    summary.insert(0,"measure",q.columns)
    return s,summary,q


if __name__=="__main__":
    e,data = collect([ROOT])
    s,g,q = audit(e,**data)
    print(len(e),s.active.gt(0).sum(),s.increase.sum(),s.decrease.sum())
    print(s[s.active>0].iloc[:15,:8].to_string(index=False))
    print(g.iloc[:,:4].to_string(index=False))
    print(q.agg(["min","max","mean"]))
    for key,d in zip(["edges","sources","summary","contacts"],[e,s,g,q]):
        d.to_csv("docs/49zzgy-"+key+".csv",index=False)
    np.savez_compressed("docs/49zzgy-replay.npz",**data)
