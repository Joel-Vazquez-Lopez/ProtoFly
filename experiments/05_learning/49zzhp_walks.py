"""Fresh independent approaches with an arrival-based feedback sign."""
from importlib import import_module
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ho = import_module("49zzho_fresh")
rules = import_module("49zw_omissions")


def schedule(freeze=False):
    rng = np.random.default_rng(520000)
    rows = []
    for initial in range(2):
        for ep in range(2):
            for j,c in enumerate(rng.permutation(np.tile(np.arange(4),2))):
                h = 2*j+initial
                rows.append([h,initial,ep+1,520101+2*h+ep,c//2,c%2])
    d = pd.DataFrame(rows,columns="history initial episode seed layout first".split()).sort_values(
        ["history","episode"],ignore_index=True)
    assert d.seed.nunique()==32 and d.groupby(["initial","episode","layout","first"]).size().eq(2).all()
    path = Path("docs/49zzhp-schedule.csv")
    if freeze:
        for p in Path("docs").glob("49*-*.csv"):
            fields = [k for k in pd.read_csv(p,nrows=0).columns if "seed" in k.lower()]
            if fields:
                for _,col in pd.read_csv(p,usecols=fields).items():
                    assert not pd.to_numeric(col,errors="coerce").isin(d.seed).any(),p
        d.to_csv(path,index=False,mode="x")
    else:
        pd.testing.assert_frame_equal(pd.read_csv(path),d)
    return d


def evidence(ev):
    c,t = ev.T
    z = np.bincount(c[t+19<10000],minlength=3)
    return int(z@[5,7,6])


def simulate(block,brain,roots,edges,trial,outcome,opposite=False):
    from brian2 import ms
    d = schedule()
    if opposite:
        d["initial"] ^= 1
    tag = "hq" if opposite else "hp"
    ids = np.searchsorted(roots,ho.sources())
    np.testing.assert_array_equal(roots[ids],ho.sources())
    edges.use_reference = True

    def prepare(trace):
        edges.trace = trace.copy()
        edges.log.clear()
        edges.whole.clear()

    def walk(row,trace):
        prepare(trace)
        chosen,v,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
        diag = np.asarray(edges.log)
        start = len(brain.mon.i)
        end = float(brain.net.t/ms)
        out = outcome(pose,goals,v,row.initial,False)
        c = np.asarray(brain.mon.i[start:])
        t = np.rint((np.asarray(brain.mon.t[start:]/ms)-end)*10).astype(int)
        m = np.isin(c,ids)
        ev = np.stack([np.searchsorted(ids,c[m]),t[m]],axis=1)
        signed = -1 if out[0]<0 else 30*int(evidence(ev)>60)
        return (np.asarray(x),diag,scores),path,[chosen,*out],ev,rules.update(trace,v,signed)

    for h in range(block,16,2):
        dest = Path(f"results/exp49zz{tag}_{h}.npz")
        r,s = d[d.history==h].itertuples()
        if dest.exists():
            with np.load(dest) as f:
                np.testing.assert_array_equal(f["seeds"],[r.seed,s.seed])
            continue
        zero = np.zeros(5068)
        first,p1,f1,e1,w = walk(r,zero)
        if opposite:
            with np.load(f"results/exp49zzhp_{h}.npz") as f:
                np.testing.assert_array_equal(f["path1"],p1)
                np.testing.assert_array_equal(f["feedback"][0,:2],f1[:2])
                for name,val in zip(["obs","diag","scores"],first):
                    np.testing.assert_array_equal(f[name][0],val)
        second,p2,f2,e2,final = walk(s,w)
        tests = [first,second]
        for trace in [zero,-w]:
            prepare(trace)
            tests.append(trial(s.seed,s.layout,s.first,observe_only=True))
        x,diag,scores = [np.stack(parts) for parts in zip(*tests,strict=True)]
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,seeds=[r.seed,s.seed],obs=x,diag=diag,scores=scores,
                            feedback=[f1,f2],traces=[w,final],path1=p1,path2=p2,ev1=e1,ev2=e2,roots=roots[ids])
        tmp.replace(dest)
        print("saved",h,flush=True)


if __name__=="__main__":
    if sys.argv[1]=="freeze":
        schedule(True)
    else:
        block = int(sys.argv[1])
        assert block in [0,1]
        import_module("49zv_taste").main(block,two_spike_events=True,independent_targets=True,trio_walks=True,opposite="--opposite" in sys.argv)
