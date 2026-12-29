"""A06 audit. Time is measured in 0.1 ms ticks from simulation start."""
import numpy as np
import pandas as pd
from matched import SEEDS,TYPES,pairs,groups


def first(mask,scale):
    hits = np.flatnonzero(mask)
    return hits[0]*scale if hits.size else np.nan


def score(seed,f):
    tick,stream = np.where(np.random.default_rng(seed).random((50000,15))<.005)
    for k,v in [("tick",tick),("stream",stream),("targets",pairs(seed))]:
        np.testing.assert_array_equal(f[k],v)
    assert np.all((f["t"]>=0)&(f["t"]<100000))
    rows = []
    for label,(p,sign) in groups(seed).items():
        l,r = [np.bincount(f["t"][np.isin(f["root"],ids)],minlength=100000) for ids in p.T]
        d = sign*(l-r)
        bins = d.reshape(200,500).sum(1)
        onset = first(np.convolve((bins>0).astype(int),np.ones(3),"valid")==3,50)
        rows.append([seed,label,len(tick),sign,l[:50000].sum(),r[:50000].sum(),
                     l[50000:].sum(),r[50000:].sum(),first(d!=0,.1),onset,
                     np.clip(.4*bins,-1,1).sum() if label=="DNa02" else np.nan])
    return pd.DataFrame(rows,columns="seed group pulses_per_side sign on_l on_r off_l off_r unequal_ms onset_ms target_sum".split())


def audit():
    rows = []
    for seed in SEEDS:
        with np.load(f"docs/phase2-a06-{seed}.npz") as f:
            rows.append(score(seed,f))
    a = pd.concat(rows,ignore_index=True)
    m = a[a.group=="DNa02"].set_index("seed")
    bias = all(((m[k+"_l"]>=50)&(m[k+"_l"]>2*m[k+"_r"])).all() for k in ["on","off"])
    prior = (a.onset_ms<a.seed.map(m.onset_ms))&(a.sign*(a.on_l-a.on_r)>0)&(a.sign*(a.off_l-a.off_r)>0)
    hits = [k for k in TYPES if prior[a.group==k].all()]
    return a,bias,hits


if __name__=="__main__":
    a,bias,hits = audit()
    print(a.to_string(index=False),bias,hits)
    a.to_csv("docs/phase2-a06-summary.csv",index=False)
