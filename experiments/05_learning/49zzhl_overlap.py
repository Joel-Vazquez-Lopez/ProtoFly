"""Optimistic alignment and terminal drive requirements at left PAM11."""
from importlib import import_module

import numpy as np
import pandas as pd

hk = import_module("49zzhk_inhibition")
hi,read = hk.hi,hk.read


def required(base,signal):
    if base.max()>7:
        return 0.
    m = signal>0
    return np.min((7-base[m])/signal[m],initial=np.inf)


def audit():
    data = hk.load("hf-replay")
    e = read("ha-edges").query("target==@hk.PAM")
    w = np.zeros(len(data["ids"]))
    w[np.searchsorted(data["ids"],e.source)] = e.weight
    _,src,_ = hi.layout()
    links = e[(e.weight>0)&e.source.isin(src)]
    idx = np.searchsorted(src,links.source)
    cb = hk.load("hd-replay")
    r = read("hc-sources").query("target==@hi.hd.ROOT")
    gain = np.zeros(len(cb["ids"]))
    gain[np.searchsorted(cb["ids"],r.source)] = r.weight*np.where(r.increase,hi.hf.he.GAIN,1.)
    ref = hk.load("hi-metrics")["values"]
    d = read("hk-contacts")
    rows,signals = [],[]
    split = hi.gz.gy.split
    series = zip(hi.drives(**hk.load("hi-replay")),split(data["events"],data["lengths"]),
                 split(cb["events"],cb["lengths"]),strict=True)
    for i,((_,exc,_,_),base,stim) in enumerate(series):
        c,t = base.T
        z = np.bincount(t,weights=.275*w[c],minlength=9981).astype(float)
        native = hk.hj.kernel(z)
        for k,weight in zip(idx,links.weight):
            if ref[i,1,k]>7:
                spikes = hi.hf.spikes(exc[k])
                np.add.at(z,spikes[spikes<9981],.275*weight)
        added = hk.hj.kernel(z)
        c,t = stim.T
        out = hi.hf.spikes(np.bincount(t,weights=.275*gain[c],minlength=9981))
        signal = hk.hj.kernel(.275*w[np.searchsorted(data["ids"],hi.hd.ROOT)]*np.bincount(out[out<9981],minlength=9981))
        np.testing.assert_allclose([added.max(),(added+signal).max()],d.loc[i,["before","after"]].to_numpy(float),atol=1e-7,rtol=0)
        bound = added.max()+signal.max()
        rows.append([signal.max(),(signal.argmax()+19)/10 if len(out) else -1,
                     abs(added.argmax()-signal.argmax())/10 if len(out) else -1,bound,bound-d.after[i],
                     required(native,signal),required(added,signal)])
        signals.append([native,added,signal])
    d[["signal","signal_ms","gap_ms","aligned","loss","native_gain","added_gain"]] = rows
    pos = hi.masks()
    checks = []
    for j,key in enumerate(["native_gain","added_gain"]):
        q = d.loc[pos,key].to_numpy().reshape(6,8)
        lower = max(np.sort(q,axis=1)[:,6].max(),*(np.sort(q[:,p::2],axis=1)[:,2].max() for p in (0,1)))
        upper = d.loc[~pos,key].min()
        assert np.isfinite(lower) and lower<upper
        test = lower+1e-6
        hit = np.array([(v[j]+test*v[2]).max()>7 for v in signals])
        np.testing.assert_array_equal(hit,d[key]<test)
        assert hi.reliable(hit).item() and not hit[~pos].any()
        checks.append([key,lower,upper,test,hit[pos].sum(),hit[~pos].sum()])
    s = hk.hj.summary(pd.DataFrame(dict(mode=["after","aligned"])),d[["after","aligned"]].to_numpy())
    return d,s,pd.DataFrame(checks,columns="mode lower upper test hits controls".split())


if __name__=="__main__":
    d,s,g = audit()
    print(s.to_string(index=False))
    print(g.to_string(index=False))
    print(d[d.signal>0][["gap_ms","loss"]].median())
    print(d.groupby("panel").aligned.agg(["min","max"]))
    for key,q in zip(["contacts","summary","bounds"],[d,s,g]):
        q.to_csv("docs/49zzhl-"+key+".csv",index=False)
