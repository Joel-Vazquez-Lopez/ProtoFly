"""Rapid reversal across fresh walks with paired old-policy decisions."""
from importlib import import_module

import numpy as np
import pandas as pd

hv = import_module("49zzhv_score")
hx = import_module("49zzhx_fast")


def audit(old_seed,old_scores,**data):
    d = hv.verify(hx.schedule(),old_seed=old_seed,old_scores=old_scores,fast=True,**data)
    rows = []
    for k,r in enumerate(d[d.event=="switch"].itertuples()):
        w = d.iloc[r.Index-1:r.Index+5]
        assert w.history.eq(r.history).all() and len(w)==6
        lag, = np.flatnonzero(w.event=="omit")-1
        assert lag in [1,2]
        n = w.iloc[2]
        assert old_seed[k]==n.seed
        old = (n["first"]^old_scores[k].argmax())==n.sugar
        margin = (old_scores[k,1]-old_scores[k,0])*(1 if n["first"]!=n.sugar else -1)
        rows.append([r.history,r.initial,r.episode,1+k%2,r.sugar,lag,*w.correct.tolist(),
                     w.correct.iloc[lag+1],w.correct.iloc[lag+2],old,margin,n.margin])
    p = pd.DataFrame(rows,columns="history initial episode number sugar lag prior at plus1 plus2 plus3 plus4 omit returned old old_margin margin".split())
    p["joint"] = p.omit&p.returned
    p["throughout"] = p[["plus1","plus2","plus3","plus4"]].all(axis=1)
    p["gain"] = p.plus1.astype(int)-p.old.astype(int)
    diff = p.groupby("history").gain.sum().to_numpy()
    prob = hv.sign_test(diff)
    gates = dict(reach=(d.contact==d.chosen).all(),upright=d.up.min()>=.8,
                 ties=(d.margin!=0).all() and (p.old_margin!=0).all(),taste=d.taste_ok.all(),
                 acquire=d[d.episode.between(2,4)].correct.sum()>=20,stable=p.prior.sum()>=14,
                 offsets=p[["plus1","plus2","plus3","plus4","omit"]].sum().min()>=14,
                 number=p.groupby("number").plus1.sum().min()>=7,lag=p.groupby("lag").plus1.sum().min()>=7,
                 joint=p.joint.sum()>=13,delay=p.groupby("lag").joint.sum().min()>=6,
                 history=p.groupby("history").joint.sum().min()>=1,throughout=p.throughout.sum()>=12)
    gates["passed"] = all(gates.values())
    gates.update(gain=diff.sum(),p=prob,improved=diff.sum()>=4 and prob<=.05)
    return d,p,pd.DataFrame([gates])


if __name__=="__main__":
    data = hv.collect(hx.schedule(),"hx")
    d,p,g = audit(**data)
    print(g.to_string(index=False))
    for k in ["lag","number","initial"]:
        print(p.groupby(k)[["prior","at","plus1","plus2","plus3","plus4","omit","returned","old","joint","throughout"]].sum())
    print(d.correct.sum(),d.up.min(),d[d.episode.between(2,4)].correct.sum())
    print(d.groupby("stimulus").total_receptor.agg(["min","max","size"]))
    for h,q in d.groupby("history"):
        print(h,q[~q.correct].episode.tolist())
    for key,v in zip(["walks","events","gates"],[d,p,g]):
        v.to_csv("docs/49zzhx-"+key+".csv",index=False)
    np.savez_compressed("docs/49zzhx-replay.npz",**data)
