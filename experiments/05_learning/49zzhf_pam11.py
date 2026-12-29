"""Refractory-limited relay drive at left PAM11 in fixed replay."""
from importlib import import_module

import numpy as np
import pandas as pd

he = import_module("49zzhe_transfer")
hd = he.hd
PAM = 720575940616882757


def spikes(z):
    # z[k] is the input that first affects voltage at tick k+19.
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    v = g = 0.
    out = []
    ready = 0
    for i,kick in enumerate(z):
        if i<ready:
            continue
        g += kick
        v = a*v+(a-b)*g/3
        g *= b
        if v>7:
            out.append(i+19)
            ready = i+22
            v = g = 0.
    assert (np.diff(out)>=22).all()
    return np.array(out,dtype=int)


def audit(ids,events,lengths):
    e = hd.gz.read("ha-edges").query("target==@PAM")
    np.testing.assert_array_equal(ids,np.union1d(e.source,[PAM]))
    w = np.zeros(len(ids))
    j = np.searchsorted(ids,e.source)
    w[j] = e.weight
    weight = w[np.searchsorted(ids,hd.ROOT)]
    assert weight==5
    with np.load("docs/49zzha-replay.npz") as f:
        all_ids = np.union1d(hd.gz.read("ha-edges").source,import_module("49zzha_partners").targets())
        expected = f["counts"][:,np.searchsorted(all_ids,e.source)]
    with np.load("docs/49zzhd-replay.npz") as f:
        r = hd.gz.read("hc-sources").query("target==@hd.ROOT")
        gain = np.zeros(len(f["ids"]))
        gain[np.searchsorted(f["ids"],r.source)] = r.weight*np.where(r.increase,he.GAIN,1.)
        recorded = hd.gy.split(f["events"],f["lengths"])
    d = hd.gz.read("hd-contacts")[["trial","panel","history","crossing"]].copy()
    rows = []
    for i,(p,q) in enumerate(zip(hd.gy.split(events,lengths),recorded,strict=True)):
        c,t = p.T
        np.testing.assert_array_equal(np.bincount(c,minlength=len(ids))[j],expected[i])
        assert (w[c]<=0).all()
        other = np.bincount(t,weights=.275*w[c],minlength=9981)
        u,v = q.T
        z = np.bincount(v,weights=.275*gain[u],minlength=9981)
        out = spikes(z)
        assert bool(len(out))==d.crossing[i]
        if len(out):
            assert out[0]==np.flatnonzero(hd.filter_kicks(z)>7)[0]+19
        signal = .275*weight*np.bincount(out[out<9981],minlength=9981)
        rows.append([len(out),hd.filter_kicks(signal).max(),max(0,hd.filter_kicks(signal+other).max())])
    d[["spikes","alone","signed"]] = rows
    kernel = hd.filter_kicks(np.r_[.275*weight,np.zeros(9999)])
    bound = sum(kernel[i:i+22].max() for i in range(0,len(kernel),22))
    assert (d.signed<=d.alone+1e-8).all() and d.alone.max()<=bound
    records = []
    for mode in ["alone","signed"]:
        hits = d[mode]>7
        pos = d.panel.str.endswith("_c")
        passed = hd.gy.fs.reliable(hits[pos].to_numpy().reshape(6,8)) and not hits[~pos].any()
        records.append([mode,bound,7/bound,d[mode].max(),hits[pos].sum(),hits[~pos].sum(),passed])
    return d,pd.DataFrame(records,columns="mode upper_bound necessary_gain peak hits false_alarms passed".split())


if __name__=="__main__":
    _,data = hd.gy.collect([PAM])
    d,g = audit(**data)
    print(g.to_string(index=False))
    print(d.groupby("panel").spikes.agg(["min","max","sum"]))
    d.to_csv("docs/49zzhf-contacts.csv",index=False)
    g.to_csv("docs/49zzhf-summary.csv",index=False)
    np.savez_compressed("docs/49zzhf-replay.npz",**data)
