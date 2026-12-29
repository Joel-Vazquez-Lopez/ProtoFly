"""Public reconstruction of two walks and matched unused choices."""
from importlib import import_module

import numpy as np
import pandas as pd

hp = import_module("49zzhp_walks")
gs = import_module("49zzgs_pair")
base = gs.gq.co.base


def collect(tag="hp"):
    stacks = {k:[] for k in ["seeds","obs","diag","scores","feedback","traces","roots"]}
    paths,events = [],[]
    for h in range(16):
        with np.load(f"results/exp49zz{tag}_{h}.npz") as f:
            for k in stacks:
                stacks[k].append(f[k])
            for i in [1,2]:
                paths.append(f[f"path{i}"])
                events.append(f[f"ev{i}"])
    return dict(**{k:np.stack(v) for k,v in stacks.items()},paths=np.concatenate(paths),
                lengths=np.array(list(map(len,paths))),events=np.concatenate(events),sizes=np.array(list(map(len,events))))


def audit(seeds,obs,diag,scores,feedback,traces,roots,paths,lengths,events,sizes,opposite=False):
    d = hp.schedule()
    if opposite:
        d["initial"] ^= 1
    np.testing.assert_array_equal(seeds,d.seed.to_numpy().reshape(16,2))
    np.testing.assert_array_equal(roots,np.tile(hp.ho.sources(),(16,1)))
    assert len(lengths)==len(sizes)==32 and lengths.sum()==len(paths) and sizes.sum()==len(events)
    beta = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip").beta.to_numpy()
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    x = np.concatenate([diag[:,:,:,1:]]+[obs[:,:,:,sides==s].sum(3,keepdims=True) for s in ["left","right"]],axis=3)
    np.testing.assert_allclose(x@beta,scores,atol=1e-7,rtol=0)
    with np.load("docs/49zzw-replay.npz") as f:
        center = f["center"]
    for k,v in zip("chosen contact mn9 left right stimulus drive off".split(),feedback.reshape(32,8).T,strict=True):
        d[k] = v.astype(int)
    chunks = np.split(paths,np.cumsum(lengths)[:-1])
    d["up"] = [q[:,13].min() for q in chunks]
    d["ms"] = lengths*50
    rows = []
    for row,p,ev in zip(d.itertuples(),chunks,np.split(events,np.cumsum(sizes)[:-1]),strict=True):
        h,i = row.history,row.episode-1
        base.audit_path(pd.DataFrame(p,columns=base.PATH[2:]).assign(episode=row.episode),row)
        assert row.chosen==row.first^scores[h,i].argmax()
        c,t = ev.T
        assert np.isin(c,[0,1,2]).all() and (np.diff(t)>=0).all() and ((t>=0)&(t<10000)).all()
        if row.contact>=0:
            np.testing.assert_array_equal(np.bincount(c[t>=1000],minlength=3)[:2],[row.left,row.right])
            assert row.drive==1200 and row.off==0 and row.stimulus==(1 if row.contact==row.initial else 2)
        effective = t+19<10000
        counts = np.bincount(c[effective],minlength=3)
        total = hp.evidence(ev)
        cum = np.cumsum(np.array([5,7,6])[c[effective]])
        assert total==counts@[5,7,6]
        latency = (t[np.flatnonzero(cum>60)[0]]+19)/10 if total>60 else -1
        y = obs[h,i]-center[diag[h,i,:,0].astype(int)]
        j = row.chosen^row.first
        v = y[j]-y[1-j]
        w = traces[h,0] if i else np.zeros(5068)
        updated = hp.rules.update(w,v/max(1.,np.linalg.norm(v)),-1 if row.contact<0 else 30*int(total>60))
        np.testing.assert_allclose(updated,traces[h,i],rtol=0,atol=1e-12)
        rows.append([*counts,total,latency,total>60,counts[2]>=11,min(row.left,row.right)>=2])
    d[["cb_left","cb_right","cb0542","total","latency","trio","single","bilateral"]] = pd.DataFrame(rows)
    d["received"] = d.contact==d.initial
    d["correct"] = d.chosen==d.initial
    a = d[d.episode==1].reset_index(drop=True)
    b = d[d.episode==2].reset_index(drop=True)
    q = a[["history","initial","received"]].copy()
    q["swapped"] = a.layout!=b.layout
    for j,key in enumerate(["learned","zero","reversed"],1):
        q[key] = (b["first"]^scores[:,j].argmax(1))==b.initial
        q[key+"_margin"] = (scores[:,j,1]-scores[:,j,0])*np.where(b["first"]==b.initial,-1,1)
    np.testing.assert_array_equal(q.learned,b.correct)
    intact = ((d.chosen==d.contact).all() and d.up.min()>=.8 and (d.trio==d.received).all()
              and a.received.nunique()==2)
    diff = q.learned.to_numpy(int)[:,None]-q[["zero","reversed"]].to_numpy(int)
    p = np.array([gs.sign_p(v) for v in diff.T])
    order = np.argsort(p)
    holm = np.empty(2)
    holm[order] = np.minimum(1,np.maximum.accumulate(p[order]*[2,1]))
    passed = intact and q.groupby("initial").learned.sum().min()>=7 and diff.sum(0).min()>=4
    s = pd.DataFrame(dict(control=["zero","reversed"],intact=intact,learned=q.learned.sum(),
                          gain=diff.sum(0),wins=(diff>0).sum(0),losses=(diff<0).sum(0),
                          p=p,holm=holm,behavior=passed,supported=(holm<=.05)&(diff.sum(0)>0)))
    return d,q,s


if __name__=="__main__":
    data = collect()
    d,q,s = audit(**data)
    print(s.to_string(index=False))
    for k in ["initial","received","swapped"]:
        print(q.groupby(k)[["learned","zero","reversed"]].sum(),q[k].sum())
    print(d.groupby("episode")[["correct","received","trio","single","bilateral"]].sum())
    print(d.up.min(),(d.contact==d.chosen).sum(),q.filter(like="margin").eq(0).sum())
    print(d[d.received].latency.describe())
    for key,v in zip(["walks","choices","gates"],[d,q,s]):
        v.to_csv("docs/49zzhp-"+key+".csv",index=False)
    np.savez_compressed("docs/49zzhp-replay.npz",**data)
