"""Frozen full-panel centroid rules evaluated on individual contacts."""
from importlib import import_module

import numpy as np
import pandas as pd

fv = import_module("49zzfv_upstream")
fs = fv.fs
CB = fs.fj.ff.CB


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    cb = np.searchsorted(roots,CB)
    np.testing.assert_array_equal(roots[cb],CB)
    pre = np.unique(pd.read_csv("docs/49zzfv-edges.csv").source)
    lookup = np.full(len(roots),-1)
    lookup[np.searchsorted(roots,pre)] = np.arange(len(pre))
    events = [None]*32
    control = np.zeros((144,2,2),int)
    def score(i,c,t):
        for j,start in enumerate([0,1000]):
            control[i,j] = np.bincount(c[t>=start],minlength=len(roots))[cb]
    for k,p,h,c,t in fs.fd.recordings():
        if k not in [0,2]:
            continue
        i = k*8+h*2+p
        score(i,c,t)
        j = lookup[c]
        m = (j>=0)&(t+19<10000)
        events[i] = np.stack([j[m],t[m]],axis=1).astype(np.int32)
    for i,c,t in fs.recordings():
        score(i+32,c,t)
    return dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))),control=control)


def margin(train,test):
    c,d = train.reshape(16,2,-1).mean(0)
    return (test-(c+d)/2)@(c-d)


def audit(events,lengths,control):
    assert len(lengths)==32 and control.shape==(144,2,2)
    with np.load("docs/49zzff-replay.npz") as f:
        x = f["counts"][:,4:8,:,:,].reshape(64,4,-1)[:,:,3:5]
    np.testing.assert_array_equal(control[32:96,0],x[:,3])
    np.testing.assert_array_equal(control[32:96,1],x[:,3]-x[:,0])
    e = pd.read_csv("docs/49zzfv-edges.csv")
    train,_ = fv.replay_peaks(e,events,lengths)
    with np.load("docs/49zzfv-metrics.npz") as f:
        test = f["peaks"]
    scores = dict(signed=margin(train[:,1],test[:,1]),positive=margin(train[:,0],test[:,0]),
                  CB0573=margin(control[:32,0],control[32:,0]),late=control[32:,1].min(1)-1.5)
    rows,details = [],[]
    for name,y in scores.items():
        q = fs.panels(y[:,None])
        for group,z in q.items():
            for i,tag in enumerate(["co","cs"]):
                v = z.ravel()[8*i:8*i+8]
                ok = v>0 if group.endswith("_c") else v<0
                rows.append([name,tag,group,ok.sum(),ok[::2].sum(),ok[1::2].sum(),
                             (v==0).sum(),fs.fj.reliable(ok.astype(int))])
                for h,value in enumerate(v):
                    details.append([name,tag,group,h,value])
    return (pd.DataFrame(rows,columns="rule tag group correct even odd ties passed".split()),
            pd.DataFrame(details,columns="rule tag group history margin".split()))


if __name__=="__main__":
    data = collect()
    s,d = audit(**data)
    print(s.pivot(index=["rule","tag"],columns="group",values="correct"))
    print(s.groupby("rule").passed.sum())
    z = d.pivot(index=["rule","tag","history"],columns="group",values="margin")
    print(pd.DataFrame({k:z[k+"_c"]>z[k+"_d"] for k in ["A","B","full"]}).groupby(["rule","tag"]).sum())
    s.to_csv("docs/49zzfx-summary.csv",index=False)
    d.to_csv("docs/49zzfx-scores.csv",index=False)
    np.savez_compressed("docs/49zzfx-replay.npz",**data)
