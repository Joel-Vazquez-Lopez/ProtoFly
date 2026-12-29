"""Hold input constant while changing only the incoming trace."""
from importlib import import_module
from pathlib import Path
import sys

import numpy as np
import pandas as pd

hs = import_module("49zzhs_collision")
MODES = ["reward","omission","hold","decay"]


def load(tag):
    with np.load(f"docs/49zz{tag}-replay.npz") as f:
        return dict(f)


def states():
    r,s = load("hr"),load("hs")
    with np.load("docs/49zzw-replay.npz") as f:
        center = f["center"]
    d = hs.design()
    for row in d[(d.arm=="omit")&d.start].itertuples():
        i = row.Index
        j = np.flatnonzero(r["seed"]==row.seed).item()
        w = s["prior"][i]
        np.testing.assert_array_equal(w,r["prior"][j])
        k = row.first^s["feedback"][i,0].astype(int)
        x = s["obs"][i]-center[s["diag"][i,:,0].astype(int)]
        v = x[k]-x[1-k]
        v = v/max(1.,np.linalg.norm(v))
        traces = np.stack([.6*w+v,.6*w-v,w,.6*w])
        np.testing.assert_array_equal(traces[0],r["prior"][j+1])
        np.testing.assert_array_equal(traces[1],s["prior"][i+1])
        yield d.iloc[i+1],traces,v,[(r,j+1),(s,i+1)]


def simulate(block,edges,trial):
    edges.use_reference = True
    for row,traces,_,refs in states():
        if row.history%2!=block:
            continue
        tests = []
        for k,w in enumerate(traces):
            edges.trace = w.copy()
            edges.log.clear()
            edges.whole.clear()
            result = trial(row.seed,row.layout,row["first"],observe_only=True)
            if k<2:
                ref,i = refs[k]
                for key,x in zip(["obs","diag","scores"],result,strict=True):
                    np.testing.assert_array_equal(x,ref[key][i])
            tests.append(result)
        path = Path(f"results/exp49zzht_{row.history}.npz")
        tmp = path.with_suffix(".partial.npz")
        np.savez_compressed(tmp,seed=row.seed,**{key:np.stack(x) for key,x in zip(["obs","diag","scores"],zip(*tests),strict=True)})
        tmp.replace(path)
        print("saved",row.history,flush=True)


def audit(seed,obs,diag,scores):
    beta = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip").beta.to_numpy()
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    x = np.concatenate([diag[:,:,:,1:]]+[obs[:,:,:,sides==s].sum(3,keepdims=True) for s in ["left","right"]],axis=3)
    np.testing.assert_allclose(x@beta,scores,atol=1e-7,rtol=0)
    rows = []
    for row,traces,v,refs in states():
        h = row.history
        assert seed[h]==row.seed
        for k,(ref,i) in enumerate(refs):
            for name,a in [("obs",obs),("diag",diag),("scores",scores)]:
                np.testing.assert_array_equal(a[h,k],ref[name][i])
        for k,w in enumerate(traces):
            margin = (scores[h,k,1]-scores[h,k,0])*(1 if row.sugar!=row["first"] else -1)
            rows.append([h,row.initial,row.seed,MODES[k],np.linalg.norm(w),w@v,margin,margin>0])
    d = pd.DataFrame(rows,columns="history initial seed mode norm projection margin correct".split())
    s = d.groupby(["mode","initial"],sort=False).correct.sum().unstack()
    s.columns = ["dm1","dm4"]
    s["hits"] = s.dm1+s.dm4
    s["ties"] = d.margin.eq(0).groupby(d["mode"]).sum()
    s["passed"] = (s.hits>=7)&(s.dm1>=3)&(s.dm4>=3)&(s.ties==0)
    return d,s.reset_index()


if __name__=="__main__":
    if sys.argv[1]=="score":
        data = {}
        for h in range(8):
            with np.load(f"results/exp49zzht_{h}.npz") as f:
                for k in f.files:
                    data.setdefault(k,[]).append(f[k])
        data = {k:np.stack(v) for k,v in data.items()}
        d,s = audit(**data)
        print(s)
        print(d.groupby("mode")[["projection","margin"]].agg(["min","max"]))
        d.to_csv("docs/49zzht-decisions.csv",index=False)
        s.to_csv("docs/49zzht-summary.csv",index=False)
        np.savez_compressed("docs/49zzht-replay.npz",**data)
    else:
        import_module("49zv_taste").main(int(sys.argv[1]),two_spike_events=True,independent_targets=True,long_trio="memory")
