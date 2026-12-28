"""Small fixed spike populations for single contact identification."""
from importlib import import_module

import numpy as np
import pandas as pd

GROUPS = {"right_CB0225":[0],"left_CB0225":[1],"left_CB0480":[2],"pair":[0,1],"trio":[0,1,2]}
DURATIONS = [100,250,500,1000]
TAGS = ["bp_dh","bp_dj","bs_dh","bs_dj","co","cs"]
PANELS = ["LB3c","LB3d","omit"]


def leaders():
    z = pd.read_csv("docs/49zzex-leaders.csv").query("scope=='GNG'")
    assert list(z.cell)==["CB0225","CB0225","CB0480"] and list(z.side)==["right","left","left"]
    assert list(z.gng)==[-110,-59,-7]
    return z


def recordings():
    for (k,r,p,h),c,t in import_module("49zzdx_afferents").dk.recordings():
        yield 2*k+r,p,h,c,t
    for k,tag in enumerate(["co","cs"],4):
        for h in range(8):
            with np.load(f"results/exp49zzfa_{tag}_{h}.npz") as r:
                for p,label in enumerate(PANELS[:2]):
                    yield k,p,h,r[label+"_cells"],r[label+"_ticks"]
            with np.load(f"results/exp49zzfc_{tag}_{h}.npz") as r:
                yield k,2,h,r["cells"],r["ticks"]


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    ids = np.searchsorted(roots,leaders().source)
    np.testing.assert_array_equal(roots[ids],leaders().source)
    counts = np.full((6,3,8,4,3),-1,int)
    for k,p,h,c,t in recordings():
        for j,idx in enumerate(ids):
            counts[k,p,h,:,j] = np.searchsorted(t[c==idx],np.array(DURATIONS)*10)
    return counts


def audit(counts):
    assert counts.shape==(6,3,8,4,3) and (counts[:4,2]==-1).all()
    assert (counts[:,:2]>=0).all() and (counts[4:]>=0).all() and (np.diff(counts,axis=3)>=0).all()
    z = leaders()
    late = counts[:4,:,:,3]-counts[:4,:,:,0]
    for k,label in enumerate(TAGS[:4]):
        np.testing.assert_array_equal((late[k,0]-late[k,1]).mean(0)*z.gng.to_numpy(),z[label])
    swap = ((np.arange(65536)[:,None]>>np.arange(16))&1).astype(float)
    rows,tests,perms = [],[],[]
    for name,ids in GROUPS.items():
        x = counts[...,ids].sum(-1)
        for j,ms in enumerate(DURATIONS):
            y = x[:,:,:,j]
            train = y[[0,2],:2]
            c,d = train.mean((0,2))
            threshold = (c+d)/2
            margin = (y-threshold)*np.array([1,-1,-1])[None,:,None]
            ok = margin>0
            passes = []
            for k,tag in enumerate(TAGS):
                for p,panel in enumerate(PANELS[:2 if k<4 else 3]):
                    a = ok[k,p]
                    valid = a.sum()>=7 and min(a[::2].sum(),a[1::2].sum())>=3
                    passes.append(valid)
                    rows.append([name,ms,tag,panel,*y[k,p],a.sum(),a[::2].sum(),a[1::2].sum(),valid])
            trials = margin[4:,:2].transpose(0,2,1).reshape(16,2)
            perms.append((1-swap)@(trials>0).sum(1)+swap@(trials<0).sum(1))
            tests.append([name,ms,len(ids),threshold,margin[[0,2],:2].min(),c>d,all(passes[:8]),
                          ok[4:,:2].sum(),ok[4:,2].sum(),all(passes[8:])])
    s = pd.DataFrame(tests,columns="group ms size threshold min_margin higher development panels omissions transfer".split())
    max_stat = np.max(perms,axis=0)
    s["p"] = (max_stat[None,:]>=s.panels.to_numpy()[:,None]).mean(1)
    s["passed"] = s.higher&s.development&s.transfer&(s.p<=.05)
    s = s.sort_values(["passed","ms","size","min_margin","group"],ascending=[False,True,True,False,True],ignore_index=True)
    return pd.DataFrame(rows,columns=["group","ms","tag","panel",*map(str,range(8)),"correct","even","odd","passed"]),s


if __name__=="__main__":
    counts = collect()
    d,s = audit(counts)
    print(s.to_string(index=False))
    d.to_csv("docs/49zzfd-counts.csv",index=False)
    s.to_csv("docs/49zzfd-summary.csv",index=False)
    np.savez_compressed("docs/49zzfd-replay.npz",counts=counts)
