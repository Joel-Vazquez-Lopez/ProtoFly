"""Audit fresh close-spacing walks and matched next-choice controls."""
from importlib import import_module

import numpy as np
import pandas as pd

hv = import_module("49zzhv_neutral")
score = import_module("49zzhr_score")
sign_test = import_module("49zzgm_peer").sign_test


def collect(d,tag="hv"):
    data = score.collect(d,tag)
    extra = {}
    for r in d.itertuples():
        with np.load(f"results/exp49zz{tag}_{r.history}_{r.episode}.npz") as f:
            for k in ["sign","receptors","panel"]+(["old_obs","old_diag","old_scores","old_seed"] if r.event==("switch" if tag=="hx" else "omit") else []):
                extra.setdefault(k,[]).append(f[k])
    return dict(**data,**{k:np.stack(v) for k,v in extra.items()})


def verify(d,sign,receptors,panel,old_obs,old_diag,old_scores,old_seed,fast=False,**data):
    np.testing.assert_array_equal(panel,np.tile(hv.hu.receptors(),(len(d),1)))
    assert receptors.shape==panel.shape and (receptors>=0).all()
    d = score.reconstruct(d,**data,signs=sign,fast=fast)
    d["total_receptor"] = receptors.sum(1)
    d["sign"] = sign
    np.testing.assert_array_equal(sign,np.where(d.trio,1,np.where(d.total_receptor>0,-1,0)))
    d["taste_ok"] = sign==d.stimulus.map({0:0,1:1,2:-1})
    beta = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip").beta.to_numpy()
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    x = np.concatenate([old_diag[:,:,1:]]+[old_obs[:,:,sides==s].sum(2,keepdims=True) for s in ["left","right"]],axis=2)
    np.testing.assert_allclose(x@beta,old_scores,atol=1e-7,rtol=0)
    return d


def audit(old_seed,old_scores,**data):
    d = verify(hv.schedule(),old_seed=old_seed,old_scores=old_scores,**data)
    rows = []
    for k,r in enumerate(d[d.event=="switch"].itertuples()):
        w = d.iloc[r.Index-1:r.Index+6]
        assert w.history.eq(r.history).all() and w.event.iloc[3]=="omit"
        at = w.iloc[4]
        assert old_seed[k]==at.seed and at.episode==r.episode+3
        old = (at["first"]^old_scores[k].argmax())==at.sugar
        margin = (old_scores[k,1]-old_scores[k,0])*(1 if at["first"]!=at.sugar else -1)
        rows.append([r.history,r.initial,r.episode,1+k%2,r.sugar,*w.correct.tolist(),old,margin,at.margin])
    p = pd.DataFrame(rows,columns="history initial episode number sugar prior at plus1 omit returned plus4 plus5 old old_margin margin".split())
    p["joint"] = p.omit&p.returned
    p["late"] = p.plus4&p.plus5
    p["gain"] = p.returned.astype(int)-p.old.astype(int)
    diff = p.groupby("history").gain.sum().to_numpy()
    prob = sign_test(diff)
    gates = dict(reach=(d.contact==d.chosen).all(),upright=d.up.min()>=.8,
                 ties=(d.margin!=0).all() and (p.old_margin!=0).all(),taste=d.taste_ok.all(),
                 acquire=d[d.episode.between(2,4)].correct.sum()>=20,stable=p.prior.sum()>=14,
                 offsets=p[["omit","returned","plus4","plus5"]].sum().min()>=14,
                 joint=p.joint.sum()>=13,odor=p.groupby("initial").joint.sum().min()>=6,
                 number=p.groupby("number").joint.sum().min()>=6,
                 history=p.groupby("history").joint.sum().min()>=1,late=p.late.sum()>=12)
    gates["passed"] = all(gates.values())
    gates.update(gain=diff.sum(),p=prob,improved=diff.sum()>=4 and prob<=.05)
    return d,p,pd.DataFrame([gates])


if __name__=="__main__":
    data = collect(hv.schedule())
    d,p,g = audit(**data)
    print(g.to_string(index=False))
    print(p.to_string(index=False))
    print(p.groupby("number")[["prior","at","plus1","omit","returned","plus4","plus5","old","joint","late"]].sum())
    print(d.correct.sum(),d.up.min(),d[d.episode.between(2,4)].correct.sum())
    print(d.groupby("stimulus").total_receptor.agg(["min","max","size"]))
    for h,q in d.groupby("history"):
        print(h,q[~q.correct].episode.tolist())
    for key,v in zip(["walks","events","gates"],[d,p,g]):
        v.to_csv("docs/49zzhv-"+key+".csv",index=False)
    np.savez_compressed("docs/49zzhv-replay.npz",**data)
