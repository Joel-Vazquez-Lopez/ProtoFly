"""A23. Cross-history actuator trim with the original A03 calibration trials."""
import sys
import numpy as np
import pandas as pd
import physical
from matched import groups,SEEDS
from calibrate import compare
from command_replay import replay
from recurrent_report import counts
from fresh import FRESH,schedule


def trims():
    a = pd.read_csv("docs/phase2-a03-summary.csv")
    result = {}
    for name,other in zip(physical.NAMES,reversed(physical.NAMES)):
        x = a[a.history==other].set_index("mode").turns
        d = physical.read(other)
        slope = (x.original-x.mirror)/(2*d.loc[d.walking==1,"target"].mean())
        result[name] = -x.straight/slope
        assert slope>0 and abs(result[name])<=.2
    return result


def sensory():
    rows = []
    for name,trim in trims().items():
        for seed in SEEDS+FRESH:
            if seed in SEEDS:
                frames = []
                for side in ["left","right"]:
                    g = groups(seed)
                    with np.load(f"docs/phase2-a10-{seed}-intact-{side}.npz") as f:
                        t,r = f["t"],f["root"]
                        q = np.bincount(f["ot"]//500,minlength=20)/len(f["orns"])
                    x,y = compare(*counts(r,t,g["DNa02"][0]),q)
                    walk = replay(counts(r,t,g["DNg100"][0]).sum(0))
                    frames.append((x[10:],y[10:],walk[10:]))
            else:
                d = pd.read_csv("docs/phase2-a22-windows.csv")
                d = d[d.seed==seed]
                frames = []
                for side in [1,-1]:
                    start,end = next((i,j) for i,j,k,s in schedule(seed) if k=="strong" and s==side)
                    sub = d.iloc[start:end]
                    frames.append((sub.raw.to_numpy(),sub.adjusted.to_numpy(),sub.walking.to_numpy()))
            l,r = frames
            y,z = [np.clip(v+trim,-1,1) for _,v,_ in frames]
            ratio = (y.sum()-z.sum())/(l[0].sum()-r[0].sum())
            rows.append([name,trim,seed,y.sum(),z.sum(),ratio,y[l[2]].sum(),z[r[2]].sum(),
                         y.sum()>0 and z.sum()<0 and ratio>=.9])
    return pd.DataFrame(rows,columns="history trim seed left right contrast_ratio walking_l walking_r passed".split())


def audit(data):
    a = physical.audit(data,trims())
    prev = pd.read_csv("docs/phase2-a21-summary.csv")
    a["improved"] = a.turns.abs()<prev.turns.abs()
    a["passed"] &= a.improved
    return a,sensory()


if __name__=="__main__":
    arg = sys.argv[1]
    if arg in physical.NAMES:
        print(trims(),flush=True)
        physical.simulate(arg,physical.trace(arg,trims()[arg]),{"trim":1})
    else:
        data = {n:pd.read_csv(f"results/phase2_{n}_trim.csv",float_precision="round_trip").to_numpy() for n in physical.NAMES}
        for k,d in zip(["summary","sensory"],audit(data)):
            print(d.round(3).to_string(index=False))
            d.to_csv(f"docs/phase2-a23-{k}.csv",index=False)
        np.savez_compressed("docs/phase2-a23.npz",**data)
