"""Audit continuous memory, path and sensory evidence before event scoring."""
from importlib import import_module

import numpy as np
import pandas as pd

hr = import_module("49zzhr_long")
base = import_module("49zzhp_score").base


def collect(d,tag="hr"):
    stacks = {k:[] for k in ["seed","obs","diag","scores","feedback","prior","updated","roots"]}
    paths,ev = [],[]
    for row in d.itertuples():
        with np.load(f"results/exp49zz{tag}_{row.history}_{row.episode}.npz") as f:
            for k in stacks:
                stacks[k].append(f[k])
            paths.append(f["path"])
            ev.append(f["events"])
    return dict(**{k:np.stack(v) for k,v in stacks.items()},paths=np.concatenate(paths),
                lengths=np.array(list(map(len,paths))),events=np.concatenate(ev),sizes=np.array(list(map(len,ev))))


def reconstruct(d,seed,obs,diag,scores,feedback,prior,updated,roots,paths,lengths,events,sizes,starts=None,signs=None,fast=False):
    d = d.copy()
    np.testing.assert_array_equal(seed,d.seed)
    np.testing.assert_array_equal(roots,np.tile(hr.hp.ho.sources(),(len(d),1)))
    assert len(lengths)==len(sizes)==len(d) and lengths.sum()==len(paths) and sizes.sum()==len(events)
    beta = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip").beta.to_numpy()
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    x = np.concatenate([diag[:,:,1:]]+[obs[:,:,sides==s].sum(2,keepdims=True) for s in ["left","right"]],axis=2)
    np.testing.assert_allclose(x@beta,scores,atol=1e-7,rtol=0)
    with np.load("docs/49zzw-replay.npz") as f:
        center = f["center"]
    for k,v in zip("chosen contact mn9 left right stimulus drive off".split(),feedback.T,strict=True):
        d[k] = v.astype(int)
    np.testing.assert_array_equal(d.chosen,d["first"]^scores.argmax(1))
    d["correct"] = d.contact==d.sugar
    d["margin"] = (scores[:,1]-scores[:,0])*np.where(d["first"]==d.sugar,-1,1)
    stim = np.where(d.contact<0,-1,np.where(d.event=="omit",0,np.where(d.correct,1,2)))
    np.testing.assert_array_equal(stim,d.stimulus)
    np.testing.assert_array_equal(d.drive,1200*(stim>0))
    assert not d.off.any()
    chunks = np.split(paths,np.cumsum(lengths)[:-1])
    d["up"] = [q[:,13].min() for q in chunks]
    d["ms"] = lengths*50
    rows = []
    for r,p,ev in zip(d.itertuples(),chunks,np.split(events,np.cumsum(sizes)[:-1]),strict=True):
        i = r.Index
        base.audit_path(pd.DataFrame(p,columns=base.PATH[2:]).assign(episode=r.episode),r)
        c,t = ev.T
        assert np.isin(c,[0,1,2]).all() and (np.diff(t)>=0).all() and ((t>=0)&(t<10000)).all()
        if r.contact>=0:
            np.testing.assert_array_equal(np.bincount(c[t>=1000],minlength=3)[:2],[r.left,r.right])
        valid = t+19<10000
        counts = np.bincount(c[valid],minlength=3)
        total = hr.hp.evidence(ev)
        assert total==counts@[5,7,6]
        cum = np.cumsum(np.array([5,7,6])[c[valid]])
        latency = (t[np.flatnonzero(cum>60)[0]]+19)/10 if total>60 else -1
        w = np.zeros(5068) if r.episode==1 else updated[i-1]
        if starts is not None and i in starts:
            w = starts[i]
        np.testing.assert_array_equal(prior[i],w)
        y = obs[i]-center[diag[i,:,0].astype(int)]
        j = r.chosen^r.first
        v = y[j]-y[1-j]
        if r.contact>=0:
            sign = (1 if total>60 else -1) if signs is None else signs[i]
            carry = 0 if fast and sign<0 else .6
            w = carry*w+sign*(v/max(1.,np.linalg.norm(v)))
        np.testing.assert_array_equal(w,updated[i])
        rows.append([*counts,total,latency,total>60,counts[2]>=11,min(r.left,r.right)>=2])
    d[["cb_left","cb_right","cb0542","total","latency","trio","single","bilateral"]] = pd.DataFrame(rows)
    d["received"] = d.stimulus==1
    return d


def outcomes(d):
    rows = []
    for h,z in d.groupby("history"):
        for kind in ["switch","omit"]:
            events = z[z.event==kind]
            assert len(events)==2
            for n,r in enumerate(events.itertuples(),1):
                window = d.iloc[r.Index-1:r.Index+4]
                assert len(window)==5 and window.history.eq(h).all()
                rows.append([h,r.initial,r.episode,kind,n,r.sugar,*window.correct.tolist()])
    return pd.DataFrame(rows,columns="history initial episode kind number sugar prior at plus1 plus2 plus3".split())


def audit(**data):
    d = reconstruct(hr.schedule(),**data)
    a = outcomes(d)
    a["late"] = a.plus2&a.plus3
    o = a[a.kind=="omit"]
    gates = dict(reach=(d.contact==d.chosen).all(),upright=d.up.min()>=.8,
                 taste=(d.trio==d.received).all(),ties=(d.margin!=0).all(),
                 acquire=d[d.episode.between(2,4)].correct.sum()>=20,stable=a.prior.sum()>=28,
                 omit=o["at"].sum()>=14,returns=o.plus1.sum()>=14,joint=(o["at"]&o.plus1).sum()>=13,
                 offsets=a.groupby("kind")[["plus2","plus3"]].sum().min().min()>=14,
                 late=a.groupby("kind").late.sum().min()>=12,
                 odor=a.groupby(["kind","initial"]).late.sum().min()>=6,
                 history=a.groupby(["kind","history"]).late.sum().min()>=1)
    gates["passed"] = all(gates.values())
    return d,a,pd.DataFrame([gates])


def report(tag,d,a,g,data):
    print(g.to_string(index=False))
    print(a.groupby(["kind","number"])[["prior","at","plus1","plus2","plus3","late"]].sum())
    print(a.groupby(["kind","initial"]).late.sum())
    print("correct",d.correct.sum(),"upright",d.up.min(),"acq",d[d.episode.between(2,4)].correct.sum())
    print("detector errors",[(k,int((d[k]!=d.received).sum())) for k in ["trio","single","bilateral"]])
    for key,v in zip(["walks","events","gates"],[d,a,g]):
        v.to_csv("docs/49zz"+tag+"-"+key+".csv",index=False)
    np.savez_compressed("docs/49zz"+tag+"-replay.npz",**data)


if __name__=="__main__":
    data = collect(hr.schedule())
    report("hr",*audit(**data),data)
