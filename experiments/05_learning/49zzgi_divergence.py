"""Decompose the complementary control at matched starts and first choice splits."""
from importlib import import_module

import numpy as np
import pandas as pd

paired = import_module("49zzgg_compare")
live = import_module("49zzgg_live")


def audit():
    lock = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip")
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    beta = lock.beta.to_numpy()
    keep = lock.feature.isin(live.selected().astype(str)).to_numpy()
    assert keep.sum()==12
    mb = np.arange(32)<30
    groups = dict(pair=keep,other=mb&~keep,kc=~mb)
    values = {}
    for tag in ["cs","gg","gh"]:
        d,_,a = paired.data(tag)
        if tag=="cs":
            original = d
            direction = 2*(d.chosen!=d["first"]).to_numpy().astype(int)-1
            start = a["traces"][d.episode==2]
        np.testing.assert_array_equal(a["traces"][d.episode==2],start)
        x = np.concatenate([a["diag"][:,:,1:]]+[a["obs"][:,:,sides==k].sum(2,keepdims=True)
                                                 for k in ["left","right"]],axis=2)
        z = (x[:,1].astype(float)-x[:,0])*beta
        np.testing.assert_allclose(z.sum(1),d.second_score-d.first_score,atol=1e-7,rtol=0)
        values[tag] = z*direction[:,None]
    second = np.flatnonzero(d.episode==2)
    assert len(second)==8
    gap = values["cs"]-values["gh"]
    order = np.argsort(-gap[second,:30].mean(0),kind="stable")
    ranks = lock.iloc[order[:]].copy()
    ranks["mean_gap"] = gap[second][:,order].mean(0)
    ranks = ranks.merge(pd.read_csv("docs/49zzg-cells.csv")[["root","cell_type","side"]].assign(
        feature=lambda x:x.root.astype(str)),on="feature").drop(columns="root")
    groups["leader"] = np.arange(32)==order[0]
    split = []
    for h in range(8):
        for i in d.index[(d.history==h)&(d.arm=="prefix")]:
            if d.chosen[i]!=original.chosen[i]:
                split.append(i)
                break
            assert d.contact[i]==original.contact[i]
            assert (min(d.left[i],d.right[i])>=2)==(min(original.left[i],original.right[i])>=2)
    rows = []
    for label,idx in [("second",second),("split",split)]:
        for i in idx:
            row = dict(stage=label,history=d.history[i],initial=d.initial[i],episode=d.episode[i],
                       changed=d.chosen[i]!=original.chosen[i])
            for k,v in values.items():
                row[k] = v[i].sum()
                for name,m in groups.items():
                    row[k+"_"+name] = v[i,m].sum()
            for name,m in groups.items():
                row["restore_"+name] = row["gh"]+gap[i,m].sum()
            rows.append(row)
    q = pd.DataFrame(rows)
    summary = []
    for label,z in q.groupby("stage"):
        for key in ["cs","gg","gh",*["restore_"+k for k in groups]]:
            ok = z[key]>0
            counts = [ok[z.initial==j].sum() for j in [0,1]]
            summary.append([label,key,len(z),z[key].mean(),ok.sum(),*counts,ok.sum()>=7 and min(counts)>=3])
    return ranks,q,pd.DataFrame(summary,columns="stage group n mean hits initial0 initial1 passed".split())


if __name__=="__main__":
    r,q,s = audit()
    print(r.head(4).to_string(index=False))
    print(q.query("stage=='split'")[["history","episode","cs","gg","gh"]].to_string(index=False))
    print(s.to_string(index=False))
    for label,frame in [("ranks",r),("trials",q),("summary",s)]:
        frame.to_csv("docs/49zzgi-"+label+".csv",index=False)
