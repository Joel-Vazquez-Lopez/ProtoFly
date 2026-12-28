"""Presynaptic contrasts and synchronous excitation bounds at two PAM cells."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter

fs = import_module("49zzfs_silence")


def volley(weight):
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    kicks = np.zeros(9981)
    def maximum(n):
        kicks[:] = 0
        kicks[:20*n:20] = .275*weight
        return lfilter([(a-b)/3],[1,-a-b,a*b],kicks).max()
    lo,hi = 0,500
    if maximum(hi)<=7:
        return maximum(1),-1
    while hi-lo>1:
        mid = (hi+lo)//2
        if maximum(mid)>7:
            hi = mid
        else:
            lo = mid
    assert maximum(hi)>7 and maximum(hi-1)<=7
    return maximum(1),hi


def audit():
    targets = pd.read_csv("docs/49zzgb-order.csv").head(2)
    assert targets.root.tolist()==[720575940630536441,720575940616882757]
    e = pd.read_csv("docs/49zzeb-edges.csv")
    pam = pd.read_csv("docs/49zzfs-cells.csv")
    with np.load("docs/49zzfs-metrics.npz") as f:
        m = pam.root.isin(targets.root)
        assert m.sum()==2 and not f["drive"][:,m].any() and not f["actual"][:,m].any()
    n = pd.read_csv("docs/49zzfu-sources.csv")
    with np.load("docs/49zzfu-replay.npz") as f:
        n["spikes"] = f["counts"].sum(0)
    z = e[(e.weight>0)&e.target.isin(targets.root)].merge(n,left_on="source",right_on="root",validate="many_to_one")
    assert len(z)==15 and not z.spikes.any()
    z = z[["target","source","cell","side","weight","spikes","eligible","pam","mb"]].copy()
    fvn = pd.read_csv("docs/49zzfv-sources.csv")
    with np.load("docs/49zzfv-metrics.npz") as f:
        peaks = f["peaks"]
    stats = fvn[["root","positive_peak","signed_peak","stage"]].copy()
    stats["crossings"] = (peaks[:,0]>7).sum(0)
    for k,label in enumerate(["positive","signed"]):
        q = fs.panels(peaks[:,k])
        y = np.concatenate([q[g+"_c"]-q[g+"_d"] for g in ["A","B","full"]]+[q["full_c"]-q["omit"]])
        y = y.reshape(8,8,-1)
        for key,direction in [("up",1),("down",-1)]:
            v = y*direction
            stats[label+"_"+key] = fs.reliable(v>0)&(v.mean(1)>0).all(0)
        for name,x in zip(["A","B","full","omit"],np.split(y,4)):
            stats[label+"_"+name] = x.mean((0,1))
    z = z.merge(stats,left_on="source",right_on="root",how="left",validate="many_to_one").drop(columns="root")
    assert (z.eligible==z.stage.notna()).all()
    rows = []
    for r in targets.itertuples():
        w = z[z.target==r.root].weight
        rows.append([r.root,r.cell,r.side,len(w),w.sum(),*volley(w.sum()),w.max(),*volley(w.max())])
    return z,pd.DataFrame(rows,columns="root cell side inputs weight peak volleys strongest single_peak single_volleys".split())


if __name__=="__main__":
    d,s = audit()
    print(d.iloc[:,:13].to_string(index=False))
    print(d.filter(regex="_up|_down").sum())
    print(s.to_string(index=False))
    d.to_csv("docs/49zzgc-inputs.csv",index=False)
    s.to_csv("docs/49zzgc-volley.csv",index=False)
