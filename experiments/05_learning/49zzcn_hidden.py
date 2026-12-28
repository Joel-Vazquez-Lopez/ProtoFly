"""A single unexpected omission at the carried-memory fork."""
from importlib import import_module
import numpy as np
import pandas as pd

cj = import_module("49zzcj_second")
base = cj.base


def inputs():
    d = pd.read_csv("docs/49zzcj-results.csv",float_precision="round_trip")
    p = pd.read_csv("docs/49zzcj-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzcj-replay.npz") as f:
        a = dict(f)
    assert all(cj.audit(d,p,a)[1].values())
    return d[d.arm=="move"],p,a


def simulate(block,edges,trial,outcome):
    d,_,a = inputs()
    rules = import_module("49zw_omissions")
    edges.use_reference = True
    for h in range(block,8,2):
        rows = d[d.history==h]
        w = a["traces"][rows.index[0]].copy()
        records,paths,obs,diag,traces,final = [],[],[],[],[],[]
        for row in rows.itertuples():
            edges.trace = w.copy()
            edges.log.clear()
            edges.whole.clear()
            chosen,vector,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            target = 1-row.initial
            contact,mn9,left,right,*stim = outcome(pose,goals,vector,target,row.offset==0)
            traces.append(w.copy())
            w = rules.update(w,vector,-1 if contact<0 else 30*int(min(left,right)>0))
            final.append(w.copy())
            paths.extend([[4*h+row.offset,row.episode,*step] for step in path])
            obs.append(x)
            diag.append(np.array(edges.log))
            records.append([row.episode,row.seed,row.layout,row.first,target,chosen,contact,mn9,
                            50*len(path),min(z[13] for z in path),*scores,left,right,*stim])
            print(h,row.offset,flush=True)
        np.savez_compressed(f"results/exp49zzcn_{h}.npz",records=records,paths=paths,obs=obs,
                            diag=diag,traces=traces,final=final)


def audit(d,p,a):
    m,paths,ref = inputs()
    assert len(d)==32 and set(p.trial)==set(range(32))
    for c in ["episode","seed","layout","first","history","initial","offset"]:
        np.testing.assert_array_equal(d[c],m[c])
    np.testing.assert_array_equal(d.sugar,1-d.initial)
    np.testing.assert_array_equal(d.correct,d.contact==d.sugar)
    stim = np.where(d.contact<0,-1,np.where(d.offset==0,0,np.where(d.correct,1,2)))
    np.testing.assert_array_equal(d.stimulus,stim)
    np.testing.assert_array_equal(d.drive,1200*(stim>0))
    assert (d.off_drive==0).all()
    detected = (d.left>0)&(d.right>0)
    np.testing.assert_array_equal(d.taste_ok,(d.contact>=0)&(detected==(stim==1)))
    scores = cj.ci.ch.reconstruct(d.assign(policy=1),a,np.zeros((32,2)))
    np.testing.assert_allclose(scores,d[["first_score","second_score"]],atol=1e-7,rtol=0)
    np.testing.assert_array_equal(d.chosen,d["first"]^scores.argmax(1))
    for row in d.itertuples():
        i = row.Index
        j = m.index[i]
        path = p[p.trial==i]
        assert len(path)*50==row.ms and (path.episode==row.episode).all() and path.up.min()==row.up
        base.audit_path(path,row)
        if row.offset==0:
            w = ref["traces"][j].copy()
        if row.offset<=1:
            for k in ["obs","diag","traces"]:
                np.testing.assert_array_equal(a[k][i],ref[k][j])
            np.testing.assert_array_equal(path[base.PATH[1:]],paths.loc[paths.trial==j,base.PATH[1:]])
            assert row.chosen==m.loc[j,"chosen"]
        np.testing.assert_array_equal(w,a["traces"][i])
        if row.contact>=0:
            x = a["obs"][i]-ref["center"][a["diag"][i,:,0].astype(int)]
            idx = row.first^row.chosen
            v = x[idx]-x[1-idx]
            w = .6*w+(1 if detected[i] else -1)*(v/max(1.,np.linalg.norm(v)))
        np.testing.assert_array_equal(w,a["final"][i])
    late = d[d.offset>=2]
    return dict(omitted=d[d.offset==0].taste_ok.sum()==8,taste=d.taste_ok.sum()>=29,
                upright=d.up.min()>=.8,returns=d[d.offset==1].correct.sum()>=7,
                late=late.correct.sum()>=14,odor=late.groupby("initial").correct.sum().min()>=6)


if __name__=="__main__":
    data = {k:[] for k in ["obs","diag","traces","final","records","paths"]}
    for h in range(8):
        with np.load(f"results/exp49zzcn_{h}.npz") as r:
            for k in data:
                data[k].append(r[k])
    a = {k:np.concatenate(v) for k,v in data.items()}
    d = pd.DataFrame(a.pop("records"),columns=base.RECORD+["left","right","stimulus","drive","off_drive"])
    for c in base.RECORD[:9]+["left","right"]:
        d[c] = d[c].astype(int)
    p = pd.DataFrame(a.pop("paths"),columns=base.PATH)
    d["history"] = d.index//4
    d["initial"] = d.history%2
    d["offset"] = d.index%4
    d["correct"] = d.contact==d.sugar
    d["taste_ok"] = (d.contact>=0)&(((d.left>0)&(d.right>0))==(d.stimulus==1))
    print(audit(d,p,a))
    print(d.groupby(["initial","offset"])[["correct","taste_ok"]].sum(),d.up.min())
    d.to_csv("docs/49zzcn-results.csv",index=False)
    p.to_csv("docs/49zzcn-paths.csv",index=False)
    np.savez_compressed("docs/49zzcn-replay.npz",**a)
