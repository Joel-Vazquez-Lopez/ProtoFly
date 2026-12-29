"""Public audit of continuous empty-arena traces. Requires only NumPy and pandas."""
from pathlib import Path
import sys

import numpy as np
import pandas as pd


def bouts(d,lo=0,hi=1200):
    active = d.walking.to_numpy()[lo+1:hi+1]
    diff = np.diff(np.r_[0,active,0])
    xy = d[["x","y"]].to_numpy()
    return [(i+lo,j+lo,np.linalg.norm(xy[j+lo]-xy[i+lo]))
            for i,j in zip(np.flatnonzero(diff==1),np.flatnonzero(diff==-1),strict=True)]


def metrics(d,lo,hi):
    q = d.iloc[lo+1:hi+1]
    xy = d[["x","y"]].to_numpy()[lo:hi+1]
    walks = bouts(d,lo,hi)
    return dict(pulses=q.pulses.sum(),spikes=q.spikes.sum(),bpn=q.bpn.sum(),
                forward=(q.dng_l+q.dng_r).sum(),left=q.dna_l.sum(),right=q.dna_r.sum(),
                feeding=(q.mn9_l+q.mn9_r).sum(),walking_s=q.walking.sum()*.05,
                walking_fraction=q.walking.mean(),bouts=len(walks),
                qualifying=sum(j-i>=10 and distance>=1 for i,j,distance in walks),
                path_mm=np.linalg.norm(np.diff(xy,axis=0),axis=1).sum(),
                displacement_mm=np.linalg.norm(xy[-1]-xy[0]),min_up=q.up.min())


def audit(condition,d,counts,motor,bpn,dt,seed,**extra):
    assert seed==(620102 if condition=="repeat" else 620101) and np.isfinite(d.to_numpy()).all()
    np.testing.assert_array_equal(d.step,np.arange(1201))
    for k in ["brain_s","body_s"]:
        np.testing.assert_allclose(d[k],d.step*.05,atol=1e-7,rtol=0)
    assert d.up.min()>=.8 and len(counts)==139255 and counts.min()>=0
    assert counts.sum()==d.spikes.sum() and counts[bpn].sum()==d.bpn.sum()
    np.testing.assert_array_equal(counts[motor],d["dng_l dng_r dna_l dna_r mn9_l mn9_r".split()].sum())
    assert (d.active<=d.spikes).all() and (d.active>=0).all()
    assert d.walking.iloc[0]==0 and d.turn.iloc[0]==0
    rate = np.full(1200,50 if condition=="on" else 0)
    if condition in ("withdraw","repeat"):
        rate[:100] = 50
    np.testing.assert_array_equal(d.rate.iloc[1:],rate)
    assert not d.loc[d.rate==0,"pulses"].any()
    assert (d.pulses.sum()>0)==(rate.sum()>0)
    walking,low,turn = False,0,0.
    retain = (1-float(dt)/.1)**round(.05/float(dt))
    for r in d.iloc[1:].itertuples():
        n = r.dng_l+r.dng_r
        low = low+1 if n<2 else 0
        walking = (walking and low<2) or n>=4
        target = np.clip(.4*(r.dna_l-r.dna_r),-1,1)
        turn = target+(turn-target)*retain
        assert r.walking==walking and abs(r.target-target)<1e-10 and abs(r.turn-turn)<1e-9
    times = d.loc[d.spikes>0,"brain_s"]
    rows = []
    for label,i,j in [("all",0,1200),("first10",0,200),("last10",1000,1200)]:
        rows.append(dict(condition=condition,window=label,**metrics(d,i,j)))
    rows[0].update(active_neurons=np.count_nonzero(counts),
                   first_active_window_end=times.min() if len(times) else -1,
                   last_active_window_end=times.max() if len(times) else -1)
    return pd.DataFrame(rows)


def publish(condition):
    src = Path("results/phase2_"+condition)
    d = pd.read_csv(src.with_suffix(".csv"),float_precision="round_trip")
    with np.load(src.with_suffix(".npz")) as f:
        data = {k:f[k] for k in f.files if k!="roots"}
        assert np.all(np.diff(f["roots"])>0)
    s = audit(condition,d,**data)
    dest = Path("docs/phase2-"+condition)
    d.to_csv(dest.with_suffix(".csv"),index=False)
    np.savez_compressed(dest.with_suffix(".npz"),**data)
    return s


if __name__=="__main__":
    s = pd.concat([publish(c) for c in sys.argv[1:]],ignore_index=True)
    print(s.round(6).to_string(index=False))
    s.to_csv("docs/phase2-a01-summary.csv",index=False)
