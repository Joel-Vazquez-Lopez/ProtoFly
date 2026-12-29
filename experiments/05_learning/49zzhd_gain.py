"""Exact first-crossing bounds on a fixed passive replay of left CB0631."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter

gz = import_module("49zzgz_upstream")
gy = gz.gy
ROOT = 720575940638663221


def filter_kicks(z):
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    return lfilter([(a-b)/3],[1,-a-b,a*b],z)


def audit(ids,events,lengths):
    e = gz.read("hc-sources").query("target==@ROOT")
    assert e.increase.sum()==3 and not e.decrease.any() and not e.plastic.any()
    np.testing.assert_array_equal(ids,np.union1d(e.source,[ROOT]))
    idx = np.searchsorted(ids,e.source)
    w = np.zeros(len(ids))
    w[idx] = e.weight
    trio = np.zeros_like(w)
    trio[idx[e.increase]] = e.loc[e.increase,"weight"]
    pre = np.union1d(gz.read("hc-edges").source,import_module("49zzhc_silent").targets())
    with np.load("docs/49zzhc-replay.npz") as f:
        counts = f["counts"][:,np.searchsorted(pre,e.source)]
    x = counts@trio[idx]
    y = counts@(w-trio)[idx]
    diffs = gy.gd.contrasts(np.column_stack([x,y,x+y]))
    rows = []
    for label,q in zip(["A0","A1","B0","B1","full0","full1","omit0","omit1"],diffs,strict=True):
        rows.append([label,*q.mean(0),*q.std(0,ddof=1),*(q>0).sum(0),(q[:,0]+q[:,1].mean()>0).sum()])
    summary = pd.DataFrame(rows,columns="group trio rest net trio_sd rest_sd net_sd trio_wins rest_wins net_wins mean_rest_wins".split())
    contacts = []
    recordings = gy.split(events,lengths)
    def kicks(c,t,weight):
        return np.bincount(t,weights=.275*weight[c],minlength=9981)
    for i,(c,t) in enumerate(ev.T for ev in recordings):
        np.testing.assert_array_equal(np.bincount(c,minlength=len(ids))[idx],counts[i])
        u = filter_kicks(kicks(c,t,trio))
        v = filter_kicks(kicks(c,t,w-trio))
        np.testing.assert_allclose(u+v,filter_kicks(kicks(c,t,w)),atol=1e-8)
        assert u.min()>=-1e-10
        bound = 0. if v.max()>7 else np.min((7-v[u>0])/u[u>0],initial=np.inf)
        assert (bound<1)==((u+v).max()>7)
        contacts.append([i,x[i],y[i],u.max(),v.max(),(u+v).max(),bound])
    d = pd.DataFrame(contacts,columns="trial trio rest trio_peak rest_peak net_peak bound".split())
    labels = gy.fs.panels(np.arange(112))
    for k,j in labels.items():
        d.loc[j.ravel(),"panel"] = k
        d.loc[j.ravel(),"history"] = np.arange(16)
    positive = d.panel.str.endswith("_c")
    control = d[~positive]
    upper = control.bound.min()
    lo = d.loc[positive,"bound"].to_numpy().reshape(6,8)
    lower = max(np.sort(lo,axis=1)[:,6].max(),*(np.sort(lo[:,j::2],axis=1)[:,2].max() for j in [0,1]))
    feasible = lower<upper and not (control.rest_peak>7).any()
    test = (lower+upper)/2 if feasible and np.isfinite(upper) else lower+1 if feasible else 1.
    passed = np.array([filter_kicks(kicks(c,t,w+(test-1)*trio)).max()>7 for c,t in (ev.T for ev in recordings)])
    np.testing.assert_array_equal(passed,d.bound<test)
    check = gy.fs.reliable(passed[positive].reshape(6,8)) and not passed[~positive].any()
    assert check==feasible
    d["crossing"] = passed
    g = pd.DataFrame([dict(lower=lower,upper=upper,zero_controls=(control.rest_peak>7).sum(),
                           feasible=feasible,test=test,hits=passed[positive].sum(),false_alarms=passed[~positive].sum())])
    return summary,d,g


if __name__=="__main__":
    e,data = gy.collect([ROOT])
    s,d,g = audit(**data)
    print(s.round(2).to_string(index=False))
    print(g.to_string(index=False))
    print(d[~d.panel.str.endswith("_c")].nsmallest(3,"bound").to_string(index=False))
    for name,q in [("summary",s),("contacts",d),("gates",g)]:
        q.to_csv("docs/49zzhd-"+name+".csv",index=False)
    np.savez_compressed("docs/49zzhd-replay.npz",**data)
