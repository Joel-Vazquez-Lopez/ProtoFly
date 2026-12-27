"""Fresh physical comparison of MN9 and CB0573 with matched seeds."""
from importlib import import_module
from pathlib import Path
import numpy as np
import pandas as pd

PATH = "docs/49zzak-schedule.csv"


def schedule():
    timing = np.random.default_rng(497000)
    sensory = np.random.default_rng(497001)
    switches = np.stack([timing.permutation([7,8]) for _ in range(2)])
    rows = []
    for h in range(4):
        switch = switches[h%2,h//2]
        for t,combo in enumerate(sensory.integers(4,size=switch+3)):
            rows.append([h,h%2,switch,t+1,497101+100*h+t,combo//2,combo%2])
    return pd.DataFrame(rows,columns="history initial switch episode seed layout first".split())


def simulate(block,edges,trial,outcome):
    manifest = pd.read_csv(PATH)
    pd.testing.assert_frame_equal(manifest,schedule())
    rules = import_module("49zw_omissions")
    for h in [block,3-block]:
        dest = Path(f"results/exp49zzak_{h}.npz")
        if dest.exists():
            continue
        memory = np.zeros((2,len(edges.trace)))
        records,paths,obs,diag,traces,final = [],[],[],[],[],[]
        for row in manifest[manifest.history==h].itertuples():
            shared = np.array_equal(*memory)
            target = row.initial ^ int(row.episode>=row.switch)
            for j in (0,1):
                if not j or not shared:
                    edges.trace = memory[j].copy()
                    edges.log.clear()
                    edges.whole.clear()
                    chosen,vector,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
                    contact,mn9,cbl,cbr = outcome(pose,goals,vector,target,row.episode==5)
                    sample = np.array(edges.log)
                feedback = mn9 if not j else (-1 if contact<0 else 30*int(min(cbl,cbr)>0))
                traces.append(memory[j].copy())
                memory[j] = rules.update(memory[j],vector,feedback)
                final.append(memory[j].copy())
                paths.extend([[len(records),row.episode,*step] for step in path])
                obs.append(x)
                diag.append(sample)
                records.append([row.episode,row.seed,row.layout,row.first,target,chosen,contact,mn9,
                                50*len(path),min(z[13] for z in path),*scores,cbl,cbr,j,int(shared)])
                print(h,row.episode,j,shared,contact,mn9,cbl,cbr,flush=True)
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,records=records,paths=paths,obs=obs,diag=diag,traces=traces,final=final)
        tmp.replace(dest)
