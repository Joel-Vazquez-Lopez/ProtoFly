"""Archived contact classification from fixed signed inputs to CB0631."""
from importlib import import_module
import sys

import numpy as np
import pandas as pd

hk = import_module("49zzhk_inhibition")
read = hk.read
FEATURES = ["trio","signed","positive","peak"]


def records(tag,calibration=False):
    f = hk.load(tag+"-replay")
    e = read("hc-sources").query("target==@hk.hi.hd.ROOT")
    ids = f["ids"]
    np.testing.assert_array_equal(ids,np.union1d(e.source,[hk.hi.hd.ROOT]))
    w = np.zeros(len(ids))
    w[np.searchsorted(ids,e.source)] = e.weight
    trio = e[e.increase].sort_values("source")
    assert len(trio)==3
    j = np.searchsorted(ids,trio.source)
    start = 0
    for i,n in enumerate(f["lengths"]):
        if calibration and i>=32:
            break
        c,t = f["events"][start:start+n].T
        start += n
        order = np.argsort(t)
        c,t = c[order],t[order]
        parts = (c[:,None]==j)*trio.weight.to_numpy()
        if tag=="hd":
            if i<64:
                h = i//4
                arm = "AB"[(i%4)//2]
                y = i%2==0
            else:
                h = (i-64)//3
                arm = "omit" if (i-64)%3==2 else "full"
                y = (i-64)%3==0
            label = ["co","cs"][h//8]+"_"+arm
        else:
            k,r,p,h = np.unravel_index(i,(2,2,2,8))
            label = ["bp","bs"][k]+"_"+["dh","dj"][r]
            y = p==0
        yield label,h%8,y,parts,t,w[c]


def features(tag,calibration=False,threshold=None):
    rows = []
    for label,h,y,parts,t,w in records(tag,calibration):
        arrivals = parts.sum(1)
        z = np.bincount(t,weights=.275*arrivals,minlength=9981)
        peak = hk.hj.kernel(z).max()
        when = np.flatnonzero(arrivals.cumsum()>threshold) if threshold is not None else []
        rows.append([label,h,y,arrivals.sum(),w.sum(),w.clip(min=0).sum(),peak,(t[when[0]]+19)/10 if len(when) else -1])
    return pd.DataFrame(rows,columns=["group","history","reward",*FEATURES,"latency_ms"])


def freeze():
    d = features("hd",True)
    assert len(d)==32 and set(d.group)=={"co_A","co_B"} and d.reward.sum()==16
    return d.loc[~d.reward,FEATURES].max().to_frame().T


def gates(d,names):
    rows = []
    for name in names:
        for label,q in d.groupby("group"):
            ok = q[name+"_hit"]
            hits = ok[q.reward].to_numpy()
            errors = ok[~q.reward].sum()
            assert len(hits) in (0,8)
            success = not errors and (not len(hits) or hk.hi.gz.gy.fs.reliable(hits[None,:]))
            rows.append([name,label,len(hits),hits.sum(),hits[::2].sum(),hits[1::2].sum(),errors,success])
    return pd.DataFrame(rows,columns="feature group rewards hits even odd errors passed".split())


def audit():
    lock = read("hm-lock")
    pd.testing.assert_frame_equal(lock,freeze())
    d = pd.concat([features(tag,threshold=lock.trio.item()) for tag in ["hd","he"]],ignore_index=True)
    ref = read("hd-contacts")
    np.testing.assert_allclose(d.trio[:112],ref.trio)
    np.testing.assert_allclose(d.signed[:112],ref.trio+ref.rest)
    np.testing.assert_allclose(d.peak[:112],ref.trio_peak,atol=1e-8)
    for name in FEATURES:
        delta = d[name]-lock[name].item()
        d[name+"_hit"] = delta>0
        d[name+"_margin"] = np.where(d.reward,delta,-delta)
    np.testing.assert_array_equal(d.trio_hit,d.latency_ms>=0)
    return d,gates(d,FEATURES)


if __name__=="__main__":
    if "--freeze" in sys.argv:
        lock = freeze()
        print(lock)
        lock.to_csv("docs/49zzhm-lock.csv",index=False)
    else:
        d,s = audit()
        print(s.groupby("feature")[["hits","errors","passed"]].sum())
        print(d[d.trio_hit!=d.reward].iloc[:,:8].head(12))
        print(d.groupby("reward").trio.agg(["min","max"]))
        print(d[d.reward].latency_ms.describe())
        d.to_csv("docs/49zzhm-trials.csv",index=False)
        s.to_csv("docs/49zzhm-summary.csv",index=False)
