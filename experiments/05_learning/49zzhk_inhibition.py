"""Partial inhibition feasibility and independent PAM11 recurrence."""
from importlib import import_module

import numpy as np
import pandas as pd

hj = import_module("49zzhj_delivery")
hi = hj.hi
read = hi.read
PAM = hi.hf.PAM


def load(tag):
    with np.load("docs/49zz"+tag+".npz") as f:
        return dict(f)


def recurrence(z,reset):
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    voltage = np.zeros(len(z))
    g = 0.
    fired = []
    for t in range(len(z)):
        if fired and t-fired[-1]<22:
            continue
        drive = g+z[t]
        voltage[t] = a*voltage[t-1]+(a-b)*drive/3
        g = b*drive
        if reset and voltage[t]>7:
            fired.append(t)
            g = voltage[t] = 0.
    return np.array(fired,dtype=int)+19,voltage


def intervals(bounds,src):
    pos = hi.masks()
    q = bounds[pos].reshape(6,8,-1)
    upper = np.minimum.reduce([np.sort(q,axis=1)[:,1],np.sort(q[:,::2],axis=1)[:,1],
                               np.sort(q[:,1::2],axis=1)[:,1]]).min(0)
    lower = bounds[~pos].max(0)
    selected = (lower<upper)&(lower<=1)
    hit = bounds>lower
    np.testing.assert_array_equal(selected,hi.reliable(hit)&(lower<=1))
    s = read("hi-sources")[["source","cell","side"]].copy()
    np.testing.assert_array_equal(s.source,src)
    s["lower"],s["upper"],s["possible"] = lower,upper,selected
    s["hits_at_lower"] = hit[pos].sum(0)
    return s


def audit():
    _,src,_ = hi.layout()
    data = load("hf-replay")
    e = read("ha-edges").query("target==@PAM")
    w = np.zeros(len(data["ids"]))
    w[np.searchsorted(data["ids"],e.source)] = e.weight
    links = e[(e.weight>0)&e.source.isin(src)]
    idx = np.searchsorted(src,links.source)
    cb = load("hd-replay")
    r = read("hc-sources").query("target==@hi.hd.ROOT")
    gain = np.zeros(len(cb["ids"]))
    gain[np.searchsorted(cb["ids"],r.source)] = r.weight*np.where(r.increase,hi.hf.he.GAIN,1.)
    old = load("hj-metrics")
    ref = load("hi-metrics")["values"]
    local = np.searchsorted(hj.ha.targets(),PAM)
    limits,rows = [],[]
    split = hi.gz.gy.split
    series = zip(hi.drives(**load("hi-replay")),split(data["events"],data["lengths"]),
                 split(cb["events"],cb["lengths"]),strict=True)
    for i,((signed,exc,_,_),base,stim) in enumerate(series):
        positive = hj.kernel(exc)
        inhibition = hj.kernel(exc-signed)
        assert inhibition.min()>-1e-8
        threshold = np.zeros_like(positive)
        valid = positive>7
        threshold[valid] = np.inf
        np.divide(positive-7,inhibition,out=threshold,where=valid&(inhibition>0))
        limits.append(threshold.max(1))
        c,t = base.T
        z = np.bincount(t,weights=.275*w[c],minlength=9981).astype(float)
        for k,weight in zip(idx,links.weight):
            if ref[i,1,k]<=7:
                continue
            spikes,_ = recurrence(exc[k],True)
            spikes = spikes[spikes<9981]
            assert len(spikes)==old["counts"][i,k]
            np.add.at(z,spikes,.275*weight)
        _,before = recurrence(z,False)
        np.testing.assert_allclose(max(0,before.max()),old["peaks"][i,2,local],atol=1e-7,rtol=0)
        c,t = stim.T
        out,_ = recurrence(np.bincount(t,weights=.275*gain[c],minlength=9981),True)
        np.add.at(z,out[out<9981],.275*w[np.searchsorted(data["ids"],hi.hd.ROOT)])
        _,after = recurrence(z,False)
        rows.append([max(0,before.max()),(before.argmax()+19)/10,max(0,after.max()),(after.argmax()+19)/10])
    limits = np.array(limits)
    np.testing.assert_array_equal(limits>0,ref[:,1]>7)
    np.testing.assert_array_equal(limits>1,ref[:,0]>7)
    s = intervals(limits,src)
    d = read("hd-contacts")[["trial","panel","history"]].copy()
    d[["before","before_peak_ms","after","after_peak_ms"]] = rows
    g = hj.summary(pd.DataFrame(dict(mode=["before","after"])),d[["before","after"]].to_numpy())
    return s,d,g,limits


if __name__=="__main__":
    s,d,g,limits = audit()
    print(s[s.lower>0].round(5).to_string(index=False))
    print(s.possible.sum(),g.to_string(index=False))
    print(d[d.after>7].head(12))
    for k,q in zip(["sources","contacts","summary"],[s,d,g]):
        q.to_csv("docs/49zzhk-"+k+".csv",index=False)
    np.savez_compressed("docs/49zzhk-limits.npz",bounds=limits)
