"""Optimistic feasibility bounds for single-cell threshold readouts."""
from importlib import import_module

import numpy as np
import pandas as pd

fs = import_module("49zzfs_silence")


def bounds(c,d):
    lower = d.max(0)
    upper = np.sort(c,axis=1)[:,1].min(0)
    wins = c>lower
    threshold = np.nextafter(upper,-np.inf)
    ok = upper>0
    assert np.array_equal(fs.reliable(wins),upper>lower)
    assert fs.reliable(c>threshold)[ok].all()
    errors = np.where(ok,(d>threshold).sum(0),-1)
    return lower,upper,(upper-lower)>1e-8,wins.sum(1).min(0),errors


def audit(peaks):
    n = pd.read_csv("docs/49zzfv-sources.csv")
    frames = []
    for i,mode in enumerate(["positive","signed"]):
        q = fs.panels(peaks[:,i])
        for group,arms in [("all",["A","B","full"]),("full",["full"]),("subset",["A","B"])]:
            c = np.concatenate([q[k+"_c"] for k in arms]).reshape(-1,8,len(n))
            d = np.concatenate([q[k+"_d"] for k in arms]+[q["omit"]])
            z = n[["root","cell","side"]].copy()
            z["mode"],z["group"] = mode,group
            for key,x in zip(["lower","upper","possible","worst_hits","min_errors"],bounds(c,d),strict=True):
                z[key] = x
            frames.append(z)
    p = pd.read_csv("docs/49zzfu-cells.csv").query("persistent")[["root","side","dpm"]].reset_index(drop=True)
    links = pd.read_csv("docs/49zzeb-edges.csv").query("weight>0")
    p["best"] = "excluded_only"
    for label in ["no_edge","no_arrival","below","positive_only","signed"]:
        dest = links[links.source.isin(n[n.stage==label].root)].target
        p.loc[p.root.isin(dest),"best"] = label
    return pd.concat(frames,ignore_index=True),p


if __name__=="__main__":
    with np.load("docs/49zzfv-metrics.npz") as f:
        d,p = audit(**f)
    for key,q in d.groupby(["mode","group"]):
        print(key,q.possible.sum(),q.worst_hits.max(),q[q.min_errors>=0].min_errors.min())
    print(p.groupby(["best","dpm"]).size())
    d.to_csv("docs/49zzfw-bounds.csv",index=False)
    p.to_csv("docs/49zzfw-targets.csv",index=False)
