"""A83. A single terminal walking window for coherent steering."""
import sys
import pandas as pd
import numpy as np
from burst import commands as memory
from irregular_body import signals
from noisy import BASE as REF, SEEDS, WINDOWS, schedule
from handover import path, simulate

BASE = "docs/phase2-a83-"


def commands(seed,mode):
    d = memory(seed,"memory")
    _,_,left,right = signals(seed,REF,WINDOWS)
    side = np.where((left+right>=1)&(abs(left-right)>=.4*(left+right)),np.sign(left-right),0)
    w = d.walking.to_numpy(copy=True)
    add = w[:-1] & ~w[1:] & ~d.block.to_numpy()[1:] & (side==np.r_[0,side[:-1]]) & (side*d.target.to_numpy()[1:]>0)
    d["extra"] = np.r_[False,add]
    d["walking"] = w|d.extra
    assert not add[left+right==0].any()
    return d


def screen():
    events,epochs,summary = [],[],[]
    for seed in SEEDS:
        plan = schedule(seed)
        d = commands(seed,"memory").iloc[1:]
        first,end,stop = plan[0][0],plan[-3][1],plan[-1][1]
        a = d.walking.to_numpy()
        b = a & ~d.extra.to_numpy()
        for i in np.flatnonzero(d.extra):
            events.append([seed,i,d.target.iloc[i],d.turn.iloc[i],first<=i<end])
        for j,(i,z,side,*_) in enumerate(plan[:-2]):
            t = side*d.turn.to_numpy()[i:z]
            epochs.append([seed,j,side,t[b[i:z]].sum(),t[a[i:z]].sum(),d.extra.iloc[i:z].sum()])
        for mode,w in [("memory",b),("extra",a)]:
            clean = not w[stop-10:stop].any()
            timely = clean and w[first-20:first].sum()>=12 and w[stop:stop+20].any()
            summary.append([seed,mode,w[first:end].sum(),clean,timely])
    return dict(additions=pd.DataFrame(events,columns="seed window target turn strong".split()),
                screen=pd.DataFrame(epochs,columns="seed epoch side before after additions".split()),
                commands=pd.DataFrame(summary,columns="seed mode strong clean timely".split()))


def passed(q,h):
    r = q[q.epoch>0]
    b,a = (r.groupby("side")[key].apply(lambda x:(x>0).sum()) for key in ["before","after"])
    init = q[q.epoch==0]
    z = h.pivot(index="seed",columns="mode")
    return (a.sum()>b.sum() and (a>=b).all() and (init.after>0).sum()>=(init.before>0).sum()
            and (z.clean.extra>=z.clean.memory).all() and (z.timely.extra>=z.timely.memory).all()
            and z.strong.extra.sum()<=1.05*z.strong.memory.sum())


if __name__=="__main__":
    if len(sys.argv)==1:
        f=screen()
        for name,d in f.items():
            d.to_csv(BASE+name+".csv",index=False)
        q,h = f["screen"],f["commands"]
        print("passed",passed(q,h),len(f["additions"]))
        print(q.assign(initial=q.epoch==0,b=q.before>0,a=q.after>0).groupby(["initial","side"])[["b","a","additions"]].sum())
        print(h.groupby("mode")[["strong","clean","timely"]].sum())
        print(q[(q.before>0)!=(q.after>0)])
    elif sys.argv[1]=="publish":
        from handover_report import publish
        publish(83,["memory"],commands)
    else:
        seed = int(sys.argv[1])
        assert seed in SEEDS and passed(pd.read_csv(BASE+"screen.csv"),pd.read_csv(BASE+"commands.csv"))
        if not path(83,seed,"memory").exists():
            simulate(seed,"memory",83,commands(seed,"memory"))
