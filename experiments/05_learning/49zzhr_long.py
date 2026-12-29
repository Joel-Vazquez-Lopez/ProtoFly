"""Fresh uninterrupted memory across hidden reversals and isolated omissions."""
from importlib import import_module
from itertools import combinations
from pathlib import Path
import sys

import numpy as np
import pandas as pd

hp = import_module("49zzhp_walks")


def schedule(freeze=False):
    rng = np.random.default_rng(521000)
    sensory = np.random.default_rng(521001)
    times = [c for c in combinations(range(5,22),4) if min(np.diff(c))>=4]
    rows = []
    for initial in range(2):
        designs = np.stack([sensory.permutation(4) for _ in range(24)])
        for j in range(4):
            h = initial+2*j
            events = dict(zip(times[rng.integers(len(times))],rng.permutation(["switch","omit"]*2)))
            sugar = initial
            for t,combo in enumerate(designs[:,j],1):
                event = events.get(t,"normal")
                sugar ^= int(event=="switch")
                rows.append([h,initial,t,521100+24*h+t,combo//2,combo%2,event,sugar])
    d = pd.DataFrame(rows,columns="history initial episode seed layout first event sugar".split()).sort_values(
        ["history","episode"],ignore_index=True)
    assert d.seed.nunique()==192 and d.groupby(["initial","episode","layout","first"]).size().eq(1).all()
    path = Path("docs/49zzhr-schedule.csv")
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


def simulate(block,brain,roots,edges,trial,outcome,branch=False):
    from brian2 import ms
    d = schedule()
    ids = np.searchsorted(roots,hp.ho.sources())
    np.testing.assert_array_equal(roots[ids],hp.ho.sources())
    edges.use_reference = True
    if branch:
        hs = import_module("49zzhs_collision")
        d = hs.design()
    for h in range(block,8,2):
        trace = np.zeros(5068)
        for row in d[d.history==h].itertuples():
            tag = "hr"
            if branch:
                tag = "hs"+row.arm
                if row.start:
                    with np.load(f"results/exp49zzhr_{h}_{row.episode}.npz") as f:
                        trace = f["prior"]
            dest = Path(f"results/exp49zz{tag}_{h}_{row.episode}.npz")
            if dest.exists():
                with np.load(dest) as f:
                    assert f["seed"]==row.seed
                    np.testing.assert_array_equal(f["prior"],trace)
                    trace = f["updated"]
                continue
            edges.trace = trace.copy()
            edges.log.clear()
            edges.whole.clear()
            chosen,v,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            diag = np.asarray(edges.log)
            start = len(brain.mon.i)
            end = float(brain.net.t/ms)
            out = outcome(pose,goals,v,row.sugar,row.event=="omit")
            c = np.asarray(brain.mon.i[start:])
            t = np.rint((np.asarray(brain.mon.t[start:]/ms)-end)*10).astype(int)
            m = np.isin(c,ids)
            ev = np.stack([np.searchsorted(ids,c[m]),t[m]],axis=1)
            signed = -1 if out[0]<0 else 30*int(hp.evidence(ev)>60)
            updated = hp.rules.update(trace,v,signed)
            tmp = dest.with_suffix(".partial.npz")
            np.savez_compressed(tmp,seed=row.seed,prior=trace,updated=updated,feedback=[chosen,*out],
                                obs=x,diag=diag,scores=scores,path=path,events=ev,roots=roots[ids])
            tmp.replace(dest)
            trace = updated
            print("saved",h,row.episode,flush=True)


if __name__=="__main__":
    if sys.argv[1]=="freeze":
        print(schedule(True).query("event!='normal'").groupby("history").episode.apply(list))
    else:
        block = int(sys.argv[1])
        assert block in [0,1]
        import_module("49zv_taste").main(block,two_spike_events=True,independent_targets=True,long_trio=True)
