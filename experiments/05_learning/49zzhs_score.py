"""Reconstruct both branches including matched untreated visits."""
from importlib import import_module

import numpy as np
import pandas as pd

hs = import_module("49zzhs_collision")
score = hs.score


def collect():
    d = hs.design()
    items = {}
    for r in d.itertuples():
        with np.load(f"results/exp49zzhs{r.arm}_{r.history}_{r.episode}.npz") as f:
            for k in f.files:
                items.setdefault(k,[]).append(f[k])
    for key,name,size in [("path","paths","lengths"),("events","events","sizes")]:
        parts = items.pop(key)
        items[name] = np.concatenate(parts)
        items[size] = list(map(len,parts))
    return {k:np.asarray(v) for k,v in items.items()}


def audit(**data):
    design = hs.design()
    with np.load("docs/49zzhr-replay.npz") as f:
        ref = dict(f)
    original,_,_ = score.audit(**ref)
    starts = {}
    for r in design[design.start].itertuples():
        j = original.index[original.seed==r.seed].item()
        assert original.history[j]==r.history
        starts[r.Index] = ref["updated"][j-1]
    d = score.reconstruct(design,**data,starts=starts)
    paths = [np.split(a["paths"],np.cumsum(a["lengths"])[:-1]) for a in [ref,data]]
    rows = []
    for h,z in d.groupby("history"):
        om = z[z.arm=="omit"]
        control = z[z.arm=="control"]
        j = om.index[0]
        i = original.index[original.seed==om.seed.iloc[0]].item()
        assert original.correct[i] and not original.correct[i-2:i].any()
        assert original.event.iloc[i:i+2].eq("normal").all()
        assert original.sugar[i]==om.sugar[j]
        np.testing.assert_array_equal(paths[0][i],paths[1][j])
        np.testing.assert_array_equal(ref["feedback"][i,:2],data["feedback"][j,:2])
        for k in ["prior","obs","diag","scores"]:
            np.testing.assert_array_equal(ref[k][i],data[k][j])
        assert original.stimulus[i]==1 and om.stimulus[j]==0
        q = pd.concat([original.iloc[i:i+2],control],ignore_index=True)
        for k in ["seed","first","layout","sugar","episode"]:
            np.testing.assert_array_equal(q[k],om[k])
        for t,(_,a) in enumerate(om.iterrows()):
            b = q.iloc[t]
            rows.append([h,a.initial,t,a.sugar,a.seed,b.correct,a.correct,b.margin,a.margin])
    p = pd.DataFrame(rows,columns="history initial offset sugar seed control omission control_margin omit_margin".split())
    follow = p[p.offset==1]
    diff = follow.omission.astype(int)-follow.control.astype(int)
    n = (diff!=0).sum()
    null = np.array([n-2*k.bit_count() for k in range(1<<int(n))])
    prob = (abs(null)>=abs(diff.sum())).mean()
    late = p[p.offset>=2].groupby(["initial","history"]).omission.all()
    g = dict(reach=(d.chosen==d.contact).all(),upright=d.up.min()>=.8,
             taste=(d.trio==d.received).all(),ties=(d.margin!=0).all(),
             control=p[p.offset>0].groupby("offset").control.sum().min()>=7,
             immediate=follow.omission.sum()>=7,later=p[p.offset>=2].groupby("offset").omission.sum().min()>=7,
             pairs=late.sum()>=6,odor=late.groupby(level=0).sum().min()>=3)
    g["passed"] = all(g.values())
    g.update(gains=(diff>0).sum(),losses=(diff<0).sum(),p=prob)
    return d,p,pd.DataFrame([g])


if __name__=="__main__":
    data = collect()
    d,p,g = audit(**data)
    print(g.to_string(index=False))
    print(p.groupby("offset")[["control","omission"]].sum())
    print(p[p.offset==1].to_string(index=False))
    print(d.up.min(),(d.contact==d.chosen).sum(),(d.trio==d.received).sum())
    for key,v in zip(["walks","paired","gates"],[d,p,g]):
        v.to_csv("docs/49zzhs-"+key+".csv",index=False)
    np.savez_compressed("docs/49zzhs-replay.npz",**data)
