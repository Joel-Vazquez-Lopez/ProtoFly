"""Matched PAM endpoint checks independent of route length."""
from importlib import import_module

import numpy as np
import pandas as pd

fn = import_module("49zzfn_signed")


def audit(n,events,lengths,verify=False):
    pam = n[n.pam].copy()
    assert len(pam)==307 and set(pam.root)==set(pd.read_csv("docs/49zzbp-pam.csv").root)
    assert len(lengths)==64 and lengths.sum()==len(events)
    if verify:
        with np.load("results/exp49j.npz") as f:
            roots = f["roots"]
        raw = fn.fj.recordings()
    counts = []
    trains = []
    for k,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        j,t = ev.T
        m = np.isin(j,pam.index)
        if verify:
            ix,c,ticks = next(raw)
            assert np.ravel_multi_index(ix,(16,2,2))==k
            a = (ticks<10000)&np.isin(roots[c],pam.root)
            np.testing.assert_array_equal(roots[c[a]],n.root.to_numpy()[j[m]])
            np.testing.assert_array_equal(ticks[a],t[m])
        trains.append(set(zip(j[m],t[m])))
        counts.append([np.bincount(j[t>=start],minlength=len(n))[pam.index] for start in [0,1000]])
    x = np.array(counts).reshape(2,8,2,2,2,307)
    groups = [("root",str(root),[k]) for k,root in enumerate(pam.root)]
    for keys in [["side","cell"],["side"]]:
        for label,idx in pam.groupby(keys).indices.items():
            groups.append(("_".join(keys),"/".join(label) if isinstance(label,tuple) else label,idx))
    groups.append(("all","all",np.arange(307)))
    rows = []
    for scope,label,ids in groups:
        for i,window in enumerate(["full","late"]):
            q = x[:,:,:,:,i,:][...,ids].sum(-1)
            d = q[:,:,:,0]-q[:,:,:,1]
            rows.append([scope,label,window,len(ids),*q.sum((0,1,2)),*d.mean(1).ravel(),
                         *(d>0).sum(1).ravel(),fn.gate(d),fn.gate(-d)])
    activity = []
    for side,ids in pam.groupby("side").indices.items():
        for p,panel in enumerate(["LB3c","LB3d"]):
            q = x[:,:,:,p,0,:][...,ids]
            activity.append([side,panel,len(ids),(q.sum((0,1,2))>0).sum(),q.sum(),(q.sum(-1)>0).sum()])
    pairs = []
    for k,(a,b) in enumerate(zip(trains[::2],trains[1::2])):
        pairs.append([k//16,k//2%8,"AB"[k%2],len(a&b),len(a-b),len(b-a),a==b])
    return (pd.DataFrame(rows,columns="scope label window size LB3c LB3d co_A co_B cs_A cs_B wins_co_A wins_co_B wins_cs_A wins_cs_B increase decrease".split()),
            pd.DataFrame(activity,columns="side panel size active spikes contacts".split()),
            pd.DataFrame(pairs,columns="cohort history subset common only_c only_d identical".split()))


if __name__=="__main__":
    with np.load("docs/49zzfn-replay.npz") as f:
        d,s,p = audit(pd.read_csv("docs/49zzfn-nodes.csv"),**f,verify=True)
    for name,q in [("scores",d),("activity",s),("pairs",p)]:
        q.to_csv("docs/49zzfq-"+name+".csv",index=False)
    print(s.to_string(index=False))
    print(d.groupby("scope")[["increase","decrease"]].sum())
    print(p.iloc[:,3:].sum())
    print(d.query("scope=='all'").to_string(index=False))
