"""Temporal opportunity and transfer of a fixed one-spike criterion."""
from importlib import import_module

import numpy as np
import pandas as pd

fk = import_module("49zzfk_timing")
fd = import_module("49zzfd_sources")


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    idx = np.searchsorted(roots,fk.RIGHT)
    assert roots[idx]==fk.RIGHT
    counts = np.full((6,3,8),-1,int)
    for k,p,h,c,t in fd.recordings():
        assert counts[k,p,h]==-1
        counts[k,p,h] = ((c==idx)&(t<1000)).sum()
    return counts


def audit(counts):
    assert counts.shape==(6,3,8) and (counts[:4,2]==-1).all()
    assert (counts[:,:2]>=0).all() and (counts[4:]>=0).all()
    e = pd.read_csv("docs/49zzfk-edges.csv")
    src = pd.Index(e.source).get_loc(fk.RIGHT)
    with np.load("docs/49zzfk-replay.npz") as f:
        runs = np.split(f["events"],np.cumsum(f["lengths"])[:-1])
    rows = []
    for k,tag in enumerate(["co","cs"]):
        for part,subset in enumerate("AB"):
            for ms in [100,1000]:
                post = []
                for h in range(8):
                    j,t = runs[32*k+4*h+2*part].T
                    arrival = fk.first(t[j==src]+18)
                    post.append(int(((j==len(e))&(t>arrival)&(t<10*ms)).sum()))
                ok = np.array(post)>=2
                rows.append([tag,subset,ms,*post,ok.sum(),fk.fj.reliable(ok.astype(int))])
    assert fk.fj.fi.edges().relay.iloc[0]==fk.RIGHT
    with np.load("docs/49zzfi-replay.npz") as f:
        reduced = f["n"][:,:,0,0]
    groups = [(tag,x) for tag,x in zip(fd.TAGS,counts)]
    for i,subset in enumerate("AB"):
        groups.append(("bv_"+subset,reduced[:,np.arange(8)//2%2==i]))
    scores = []
    for tag,x in groups:
        hits = (x[0]>0).sum()
        controls = x[1:][x[1:]>=0]
        fp = (controls>0).sum()
        scores.append([tag,len(x[0]),hits,len(controls),fp,x[0].min(),controls.max(),hits>=len(x[0])-1 and fp==0])
    return (pd.DataFrame(rows,columns=["tag","subset","ms",*[f"h{i}" for i in range(8)],"wins","passed"]),
            pd.DataFrame(scores,columns="tag positive hits controls errors min_hit_panel max_control passed".split()))


if __name__=="__main__":
    counts = collect()
    for name,q in zip(["later","scores"],audit(counts)):
        print(q.to_string(index=False))
        q.to_csv("docs/49zzfl-"+name+".csv",index=False)
    np.savez_compressed("docs/49zzfl-replay.npz",counts=counts)
