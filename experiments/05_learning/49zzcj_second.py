"""49zzcj. Continue the moved 49zzci histories without clearing learned traces."""
from importlib import import_module
from pathlib import Path
import sys
import numpy as np
import pandas as pd

ci = import_module("49zzci_repeat")
base = import_module("49zzp_report")
PATH = Path("docs/49zzcj-schedule.csv")


def carry():
    d = pd.read_csv("docs/49zzci-results.csv",float_precision="round_trip")
    paths = pd.read_csv("docs/49zzci-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzci-replay.npz") as r:
        a = dict(r)
    ci.ch.bw.audit_contacts(d)
    ci.ch.bw.paired.audit(d,paths,a,ci.load,ci.ch.reconstruct)
    g = d.query("policy==1 and arm=='move' and offset==3").sort_values("history")
    assert g.history.tolist()==list(range(8)) and g.correct.all() and g.detected.all()
    return a["final"][g.index].copy(),a["center"]


def load(freeze=False):
    timing = np.random.default_rng(505000)
    sensory = np.random.default_rng(505001)
    rows = []
    for initial in [0,1]:
        k = timing.permutation([1,1,2,2])
        layout = np.stack([sensory.permutation(4) for _ in range(6)])
        for j,n in enumerate(k):
            h = initial+2*j
            for t,combo in enumerate(np.r_[layout[:n,j],layout[2:,j]]):
                rows.append([h,initial,n+1,t+1,505101+100*h+t,combo//2,combo%2])
    d = pd.DataFrame(rows,columns="history initial switch episode seed layout first".split())
    d = d.sort_values(["history","episode"],ignore_index=True)
    assert len(d)==d.seed.nunique()==44
    for p in Path("docs").glob("49*-*.csv"):
        if not p.name.startswith("49zzcj-") and "seed" in pd.read_csv(p,nrows=0).columns:
            assert not d.seed.isin(pd.read_csv(p,usecols=["seed"]).seed).any(),p
    if freeze:
        carry()
        d.to_csv(PATH,index=False,mode="x")
    else:
        pd.testing.assert_frame_equal(pd.read_csv(PATH),d)
    return d


def simulate(block,edges,trial,outcome):
    manifest = load()
    bank,_ = carry()
    rules = import_module("49zw_omissions")
    edges.use_reference = True
    for h in range(block,8,2):
        dest = Path(f"results/exp49zzcj_{h}.npz")
        if dest.exists():
            continue
        memory = bank[h].copy()
        records,paths,obs,diag,traces,final = [],[],[],[],[],[]
        rows = list(manifest[manifest.history==h].itertuples())
        n = len(rows)-4
        for t,row in enumerate(rows+rows[-4:]):
            if t==n:
                fork = memory.copy()
            if t==n+4:
                memory = fork.copy()
            target = row.initial if n<=t<n+4 else 1-row.initial
            edges.trace = memory.copy()
            edges.log.clear()
            edges.whole.clear()
            chosen,vector,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            if t==n:
                prior = np.stack(edges.whole)
            if t==n+4:
                np.testing.assert_array_equal(edges.whole,prior)
            contact,mn9,left,right,*stim = outcome(pose,goals,vector,target,False)
            traces.append(memory.copy())
            memory = rules.update(memory,vector,-1 if contact<0 else 30*int(min(left,right)>0))
            final.append(memory.copy())
            paths.extend([[t,row.episode,*step] for step in path])
            obs.append(x)
            diag.append(np.array(edges.log))
            records.append([row.episode,row.seed,row.layout,row.first,target,chosen,contact,mn9,
                            50*len(path),min(z[13] for z in path),*scores,left,right,*stim])
            print(h,t,"verified",flush=True)
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,records=records,paths=paths,obs=obs,diag=diag,traces=traces,final=final)
        tmp.replace(dest)


if __name__=="__main__" and sys.argv[1:]==["--freeze"]:
    print(load(True).groupby("history").head(1))
