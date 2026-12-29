"""Frozen CB0631 gain on bp and bs original and reseeded recordings."""
from importlib import import_module

import numpy as np
import pandas as pd

hd = import_module("49zzhd_gain")
dk = import_module("49zzdk_active")
GAIN = 21.879920786727862


def collect():
    with np.load("docs/49zzhd-replay.npz") as f:
        ids = f["ids"]
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    lookup = np.full(len(roots),-1)
    j = np.searchsorted(roots,ids)
    np.testing.assert_array_equal(roots[j],ids)
    lookup[j] = np.arange(len(ids))
    events,counts = [],[]
    for idx,c,t in dk.recordings():
        assert len(events)==np.ravel_multi_index(idx,(2,2,2,8))
        assert not (roots[c]==hd.ROOT).any()
        counts.append(np.bincount(c[t+19<10000],minlength=len(roots))[j])
        m = (lookup[c]>=0)&(t+19<10000)
        events.append(np.stack([lookup[c[m]],t[m]],axis=1).astype(np.int32))
    return dict(ids=ids,counts=np.array(counts),events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def audit(ids,counts,events,lengths):
    e = hd.gz.read("hc-sources").query("target==@hd.ROOT")
    np.testing.assert_array_equal(ids,np.union1d(e.source,[hd.ROOT]))
    assert len(lengths)==64 and lengths.sum()==len(events)
    assert abs(hd.gz.read("hd-gates").test.item()-GAIN)<1e-12
    w = np.zeros(len(ids))
    trio = w.copy()
    idx = np.searchsorted(ids,e.source)
    w[idx] = e.weight
    trio[idx[e.increase]] = e.loc[e.increase,"weight"]
    rows = []
    for i,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        c,t = ev.T
        np.testing.assert_array_equal(np.bincount(c,minlength=len(ids)),counts[i])
        k,r,p,h = np.unravel_index(i,(2,2,2,8))
        for gain in [1.,GAIN]:
            kicks = np.bincount(t,weights=.275*(w+(gain-1)*trio)[c],minlength=9981)
            v = hd.filter_kicks(kicks)
            hits = np.flatnonzero(v>7)
            rows.append([dk.TAGS[k],dk.RUNS[r],dk.PANELS[p],h,gain,v.max(),bool(len(hits)),
                         (hits[0]+19)/10 if len(hits) else -1])
    d = pd.DataFrame(rows,columns="cohort run panel history gain peak crossed latency_ms".split())
    summary = []
    for key,q in d.groupby(["cohort","run","gain"]):
        pos = q[q.panel=="LB3c"].crossed.to_numpy()
        neg = q[q.panel=="LB3d"].crossed.sum()
        summary.append([*key,pos.sum(),pos[::2].sum(),pos[1::2].sum(),neg,
                        hd.gy.fs.reliable(pos[None,:]) and not neg])
    return d,pd.DataFrame(summary,columns="cohort run gain hits even odd false_alarms passed".split())


if __name__=="__main__":
    data = collect()
    d,s = audit(**data)
    print(s.to_string(index=False))
    print(d[(d.gain>1)&(d.crossed!=(d.panel=="LB3c"))].head(12))
    print(d[d.crossed].latency_ms.describe())
    d.to_csv("docs/49zzhe-trials.csv",index=False)
    s.to_csv("docs/49zzhe-summary.csv",index=False)
    np.savez_compressed("docs/49zzhe-replay.npz",**data)
