"""A70. A trailing sensory confidence gate for A56 walking."""
import numpy as np
import pandas as pd
import irregular
import noisy
from coordination import sustained
from irregular_body import signals
from reversal_gate import Controller

BASE = "docs/phase2-a70-"


def commands(seed, base=noisy.BASE, windows=noisy.WINDOWS, suppress=True):
    x,target,left,right = signals(seed,base,windows)
    gate = Controller("sensory")
    recent = []
    rows = [(0,False,0.,False,.1,0.,False,False,False)]
    for k,(active,v,l,r) in enumerate(zip(sustained(x),target,left,right),1):
        unclear = bool(l+r>=1 and abs(l-r)<.4*(l+r))
        recent = recent[-3:]+[unclear]
        block = suppress and unclear and sum(recent)>=3
        rows.append((k,active and not block,v,*gate.update(v,l,r),active,unclear,block))
    return pd.DataFrame(rows,columns="step walking target clear_turn turn_tau turn baseline unclear block".split())


def analyze(build=commands):
    rows,changes = [],[]
    for name,mod,windows in [("A55",irregular,140),("A57",noisy,240)]:
        for seed in mod.SEEDS:
            plan = mod.schedule(seed)
            first, end, stop = plan[0][0],plan[-3][1],plan[-1][1]
            d = build(seed,mod.BASE,windows).iloc[1:]
            x,_,l,r = signals(seed,mod.BASE,windows)
            idx = np.flatnonzero(d.walking!=d.baseline)
            for i in idx:
                changes.append([name,seed,i,x[i],l[i],r[i],first<=i<end,plan[-2][0]<=i<stop])
            for rule in ["baseline","walking"]:
                w = d[rule].to_numpy()
                pause = not w[stop-10:stop].any()
                timely = w[first-20:first].sum()>=12 and pause and w[stop:stop+20].any()
                rows.append([name,seed,rule,pause,timely,w[first:end].sum(),
                             sum(not w[i:j].any() for i,j,*_ in plan[:-2]),
                             ((l+r)[idx]==0).sum(),len(idx)])
    return dict(histories=pd.DataFrame(rows,columns="panel seed rule pause timely strong missed silent_changes changes".split()),
                changes=pd.DataFrame(changes,columns="panel seed window spikes left right strong weak".split()))


if __name__=="__main__":
    frames = analyze()
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv", index=False)
    print(frames["histories"].groupby(["panel","rule"]).sum())
    print(frames["changes"].groupby(["panel","strong","weak"]).size())
