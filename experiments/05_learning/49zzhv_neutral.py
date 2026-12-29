"""Fresh close switches, missing evidence and a paired negative-update control."""
from importlib import import_module
from pathlib import Path
import sys

import numpy as np
import pandas as pd

hu = import_module("49zzhu_presence")
hp = import_module("49zzhp_walks")


def schedule(freeze=False):
    rng = np.random.default_rng(522000)
    sensory = np.random.default_rng(522001)
    rows = []
    for initial in range(2):
        designs = np.stack([sensory.permutation(4) for _ in range(22)])
        for j,(s,gap) in enumerate(zip(rng.permutation([5,6,7,8]),rng.permutation([6,7,8,9]))):
            h = initial+2*j
            sugar = initial
            for t,combo in enumerate(designs[:s+gap+5,j],1):
                event = "switch" if t in [s,s+gap] else "omit" if t in [s+2,s+gap+2] else "normal"
                sugar ^= int(event=="switch")
                rows.append([h,initial,t,522100+100*h+t,combo//2,combo%2,event,sugar])
    d = pd.DataFrame(rows,columns="history initial episode seed layout first event sugar".split()).sort_values(
        ["history","episode"],ignore_index=True)
    assert d.seed.nunique()==len(d)==152 and (d.event=="omit").sum()==16
    path = Path("docs/49zzhv-schedule.csv")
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


def feedback(ev,receptors):
    if hp.evidence(ev)>60:
        return 1
    return -1 if np.any(receptors) else 0


def simulate(block,brain,roots,edges,trial,outcome,fast=False):
    from brian2 import ms
    d = import_module("49zzhx_fast").schedule() if fast else schedule()
    tag = "hx" if fast else "hv"
    ids = np.searchsorted(roots,hp.ho.sources())
    panel = np.searchsorted(roots,hu.receptors())
    np.testing.assert_array_equal(roots[ids],hp.ho.sources())
    np.testing.assert_array_equal(roots[panel],hu.receptors())
    edges.use_reference = True

    def prepare(w):
        edges.trace = w.copy()
        edges.log.clear()
        edges.whole.clear()

    for h in range(block,8,2):
        trace = np.zeros(5068)
        for row in d[d.history==h].itertuples():
            dest = Path(f"results/exp49zz{tag}_{h}_{row.episode}.npz")
            if dest.exists():
                with np.load(dest) as f:
                    assert f["seed"]==row.seed
                    np.testing.assert_array_equal(f["prior"],trace)
                    trace = f["updated"]
                continue
            prepare(trace)
            chosen,v,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            diag = np.asarray(edges.log)
            start = len(brain.mon.i)
            end = float(brain.net.t/ms)
            out = outcome(pose,goals,v,row.sugar,row.event=="omit")
            c = np.asarray(brain.mon.i[start:])
            t = np.rint((np.asarray(brain.mon.t[start:]/ms)-end)*10).astype(int)
            m = np.isin(c,ids)
            ev = np.stack([np.searchsorted(ids,c[m]),t[m]],axis=1)
            receptor = np.bincount(c,minlength=len(roots))[panel]
            sign = feedback(ev,receptor)
            ordinary = trace.copy() if out[0]<0 else .6*trace+sign*v
            updated = -v if fast and sign<0 and out[0]>=0 else ordinary
            control = {}
            if row.event==("switch" if fast else "omit"):
                nxt = d.iloc[row.Index+1]
                prepare(ordinary if fast else .6*trace-v)
                ob,di,sc = trial(nxt.seed,nxt.layout,nxt["first"],observe_only=True)
                control = dict(old_obs=ob,old_diag=di,old_scores=sc,old_seed=nxt.seed)
            tmp = dest.with_suffix(".partial.npz")
            np.savez_compressed(tmp,seed=row.seed,prior=trace,updated=updated,feedback=[chosen,*out],
                                obs=x,diag=diag,scores=scores,path=path,events=ev,roots=roots[ids],
                                receptors=receptor,panel=roots[panel],sign=sign,**control)
            tmp.replace(dest)
            trace = updated
            print("saved",h,row.episode,flush=True)


if __name__=="__main__":
    if sys.argv[1]=="freeze":
        print(schedule(True).groupby("history").size())
    else:
        block = int(sys.argv[1])
        assert block in [0,1]
        import_module("49zv_taste").main(block,two_spike_events=True,independent_targets=True,long_trio="neutral")
