"""One-step and independent win-stay, lose-shift references."""
from importlib import import_module

import numpy as np
import pandas as pd

live = import_module("49zzgg_live")


def choose(previous,sign):
    return previous^int(sign<0)


def audit():
    d = pd.read_csv("docs/49zzhx-walks.csv",float_precision="round_trip")
    assert d.taste_ok.all() and (d.chosen==d.contact).all()
    rows = []
    for h,q in d.groupby("history"):
        policy = int(q.chosen.iloc[0])
        for r in q.itertuples():
            if r.episode>1:
                one = choose(prev.chosen,prev.sign)
                policy = choose(policy,feedback)
                rows.append([r.Index,h,r.episode,r.sugar,prev.event,prev.sign,r.chosen,one,policy,
                             r.correct,one==r.sugar,policy==r.sugar])
            feedback = 0 if r.event=="omit" else 1 if policy==r.sugar else -1
            prev = r
    z = pd.DataFrame(rows,columns="trial history episode sugar previous sign learner conditional reference actual_ok conditional_ok reference_ok".split())
    assert len(z)==152
    z["disagree"] = z.learner!=z.conditional
    z["different"] = z.learner!=z.reference
    s = z.groupby("history")[["actual_ok","conditional_ok","reference_ok","disagree","different"]].sum().reset_index()
    model = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip")
    ids = model.feature.iloc[:30].astype("int64")
    pair = ids.isin(live.selected(pair_live=True))
    all12 = ids.isin(live.selected())
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    with np.load("docs/49zzhx-replay.npz") as f:
        obs = f["obs"]
        x = np.concatenate([f["diag"][:,:,1:]]+[obs[:,:,sides==k].sum(2,keepdims=True) for k in ["left","right"]],axis=2).astype(float)
    terms = (x[:,1]-x[:,0])*model.beta.to_numpy()*np.where(d.sugar==d["first"],-1,1)[:,None]
    r = d[["history","episode","sugar","layout","first","margin"]].copy()
    for name in ["stimulus","sign","layout","first"]:
        r["prev_"+name] = d.groupby("history")[name].shift()
    groups = dict(pair=np.flatnonzero(pair),ten=np.flatnonzero(all12&~pair),other=np.flatnonzero(~all12),kc=[30,31])
    for name,j in groups.items():
        r[name] = terms[:,j].sum(1)
    np.testing.assert_allclose(r[list(groups)].sum(1),d.margin,atol=1e-7,rtol=0)
    errors = r[(d.episode>1)&(d.event!="switch")&~d.correct].copy()
    assert errors.episode.tolist()==[2,13] and errors.history.eq(6).all()
    for name in groups:
        errors["without_"+name] = errors.margin-errors[name]
    return z,s,errors.reset_index(drop=True)


if __name__=="__main__":
    z,s,r = audit()
    print(s.to_string(index=False))
    print(z.groupby("previous")[["actual_ok","conditional_ok","reference_ok"]].sum())
    print(z[z.disagree|z.different].to_string(index=False))
    print(r.to_string(index=False))
    for k,q in zip(["transitions","summary","errors"],[z,s,r]):
        q.to_csv("docs/49zzhy-"+k+".csv",index=False)
