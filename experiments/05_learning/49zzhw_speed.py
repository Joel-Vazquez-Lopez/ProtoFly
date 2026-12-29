"""One-step sensitivity to the memory carry after negative or missing taste."""
from importlib import import_module
from pathlib import Path
import sys

import numpy as np
import pandas as pd

hv = import_module("49zzhv_score")


def cases():
    with np.load("docs/49zzhv-replay.npz") as f:
        ref = dict(f)
    d,_,_ = hv.audit(**ref)
    with np.load("docs/49zzw-replay.npz") as f:
        center = f["center"]
    for i in d.index[(d.sign<=0)&(d.history==d.history.shift(-1))]:
        r = d.loc[i]
        y = ref["obs"][i]-center[ref["diag"][i,:,0].astype(int)]
        j = r.chosen^r["first"]
        v = y[j]-y[1-j]
        w = -v/max(1.,np.linalg.norm(v)) if r.sign<0 else ref["prior"][i]
        yield i,r,d.loc[i+1],[ref["prior"][i+1],w],ref


def simulate(block,edges,trial):
    edges.use_reference = True
    for i,r,n,traces,ref in cases():
        if r.history%2!=block:
            continue
        tests = []
        for j,w in enumerate(traces):
            edges.trace = w.copy()
            edges.log.clear()
            edges.whole.clear()
            result = trial(n.seed,n.layout,n["first"],observe_only=True)
            if j==0:
                for key,val in zip(["obs","diag","scores"],result,strict=True):
                    np.testing.assert_array_equal(val,ref[key][i+1])
            tests.append(result)
        path = Path(f"results/exp49zzhw_{i}.npz")
        tmp = path.with_suffix(".partial.npz")
        np.savez_compressed(tmp,seed=n.seed,**{key:np.stack(x) for key,x in zip(["obs","diag","scores"],zip(*tests),strict=True)})
        tmp.replace(path)
        print("saved",i,flush=True)


def audit(seed,obs,diag,scores):
    beta = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip").beta.to_numpy()
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    x = np.concatenate([diag[:,:,:,1:]]+[obs[:,:,:,sides==s].sum(3,keepdims=True) for s in ["left","right"]],axis=3)
    np.testing.assert_allclose(x@beta,scores,atol=1e-7,rtol=0)
    rows = []
    for k,(i,r,n,_,ref) in enumerate(cases()):
        assert seed[k]==n.seed
        for key,val in zip(["obs","diag","scores"],[obs,diag,scores]):
            np.testing.assert_array_equal(val[k,0],ref[key][i+1])
        margin = (scores[k,:,1]-scores[k,:,0])*(1 if n.sugar!=n["first"] else -1)
        hit = (n["first"]^scores[k].argmax(1))==n.sugar
        assert hit[0]==n.correct
        rows.append([i,r.history,r.episode,r.event,n.seed,n.sugar,*margin,*hit,int(hit[1])-int(hit[0])])
    d = pd.DataFrame(rows,columns="trial history episode event seed sugar old_margin new_margin old new gain".split())
    assert len(d)==len(seed)
    q = d[d.event=="switch"].copy()
    assert q.groupby("history").size().eq(2).all() and len(q)==16
    p = hv.sign_test(q.groupby("history").gain.sum().to_numpy())
    wins = q.groupby(q.groupby("history").cumcount()).new.sum()
    stable = d.loc[d.event=="normal","gain"].sum()
    tie = (d[["old_margin","new_margin"]]==0).any().any()
    passed = wins.min()>=7 and q.gain.sum()>=4 and p<=.05 and stable>=-1 and not tie
    return d,pd.DataFrame([dict(first=wins.iloc[0],second=wins.iloc[1],gain=q.gain.sum(),p=p,stable=stable,tie=tie,passed=passed)])


if __name__=="__main__":
    if sys.argv[1]=="score":
        data = {}
        for i,*_ in cases():
            with np.load(f"results/exp49zzhw_{i}.npz") as f:
                for k in f.files:
                    data.setdefault(k,[]).append(f[k])
        data = {k:np.stack(v) for k,v in data.items()}
        d,g = audit(**data)
        print(g.to_string(index=False))
        print(d.groupby("event")[["old","new","gain"]].sum())
        print(pd.crosstab(d.event,d.gain))
        print(d[~d.new].head(14))
        d.to_csv("docs/49zzhw-choices.csv",index=False)
        g.to_csv("docs/49zzhw-gates.csv",index=False)
        np.savez_compressed("docs/49zzhw-replay.npz",**data)
    else:
        import_module("49zv_taste").main(int(sys.argv[1]),two_spike_events=True,independent_targets=True,long_trio="speed")
