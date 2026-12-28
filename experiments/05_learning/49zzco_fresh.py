"""Fresh three-arm validation with an empty trace per history."""
from importlib import import_module
from pathlib import Path
import sys
import numpy as np
import pandas as pd

cj = import_module("49zzcj_second")
base = cj.base
PATH = Path("docs/49zzco-schedule.csv")


def load(freeze=False):
    timing = np.random.default_rng(506000)
    sensory = np.random.default_rng(506001)
    rows = []
    for initial in [0,1]:
        k = timing.permutation([6,7,8,9])
        layout = np.stack([sensory.permutation(4) for _ in range(13)])
        for j,n in enumerate(k):
            h = initial+2*j
            for t,combo in enumerate(np.r_[layout[:n,j],layout[9:,j]]):
                rows.append([h,initial,n+1,t+1,506101+100*h+t,combo//2,combo%2])
    d = pd.DataFrame(rows,columns="history initial switch episode seed layout first".split())
    d = d.sort_values(["history","episode"],ignore_index=True)
    assert len(d)==d.seed.nunique()==92
    if freeze:
        for p in Path("docs").glob("49*-*.csv"):
            if "seed" in pd.read_csv(p,nrows=0).columns:
                assert not d.seed.isin(pd.read_csv(p,usecols=["seed"]).seed).any(),p
        d.to_csv(PATH,index=False,mode="x")
    else:
        pd.testing.assert_frame_equal(pd.read_csv(PATH),d)
    return d


def expanded():
    parts = []
    for h,g in load().groupby("history"):
        parts.append(g.iloc[:-4].assign(arm="prefix"))
        for arm in ["move","omit","stay"]:
            parts.append(g.tail(4).assign(arm=arm))
    d = pd.concat(parts,ignore_index=True)
    d["offset"] = d.episode-d.switch
    d["sugar"] = d.initial^(d.arm=="move").astype(int)
    return d


def simulate(block,edges,trial,outcome):
    d = expanded()
    rules = import_module("49zw_omissions")
    edges.use_reference = True
    for h in range(block,8,2):
        dest = Path(f"results/exp49zzco_{h}.npz")
        if dest.exists():
            continue
        w = np.zeros(5068)
        records,paths,obs,diag,traces,final = [],[],[],[],[],[]
        for row in d[d.history==h].itertuples():
            if row.offset==0:
                if row.arm=="move":
                    fork = w.copy()
                w = fork.copy()
            edges.trace = w.copy()
            edges.log.clear()
            edges.whole.clear()
            chosen,vector,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            if row.offset==0:
                if row.arm=="move":
                    prior = np.stack(edges.whole)
                else:
                    np.testing.assert_array_equal(edges.whole,prior)
            omit = row.arm=="omit" and row.offset==0
            contact,mn9,left,right,*stim = outcome(pose,goals,vector,row.sugar,omit)
            traces.append(w.copy())
            w = rules.update(w,vector,-1 if contact<0 else 30*int(min(left,right)>0))
            final.append(w.copy())
            paths.extend([[row.Index,row.episode,*step] for step in path])
            obs.append(x)
            diag.append(np.array(edges.log))
            records.append([row.episode,row.seed,row.layout,row.first,row.sugar,chosen,contact,mn9,
                            50*len(path),min(z[13] for z in path),*scores,left,right,*stim])
            print(h,row.Index,flush=True)
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,records=records,paths=paths,obs=obs,diag=diag,traces=traces,final=final)
        tmp.replace(dest)


if __name__=="__main__" and sys.argv[1:]==["--freeze"]:
    print(load(True).groupby("history").head(1))
