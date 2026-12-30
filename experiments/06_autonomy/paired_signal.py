"""A43. Paired cue decomposition for diagnosis only."""
import numpy as np
import pandas as pd
from replication import SEEDS
from fresh import schedule,generate
from recovery import groups, SEEDS as PAIR
from recovery_report import bins


def audit():
    rows = []
    for seed in SEEDS:
        g = groups(PAIR[(seed-1)%2])
        signals = {}
        for tag in ["a39","a42"]:
            rev = tag=="a42"
            with np.load(f"docs/phase2-{tag}-{seed}-0.25.npz") as f:
                t,r,n,nl = f["t"],f["root"],int(f["n"]),int(f["nl"])
                pooled = f["pooled"]
                tick,stream = generate(seed,n,nl,reverse=rev)
                np.testing.assert_array_equal(np.bincount(tick//500,minlength=140),f["applied"])
            l,h = [bins(t,r,[root]) for root in g["DNa02"][0][0]]
            for a,b,kind,sign in schedule(seed):
                if not sign:
                    continue
                side = -sign if rev else sign
                ii = stream[(tick>=a*500)&(tick<b*500)]-15
                stimulus = (ii<nl).sum()/nl-(ii>=nl).sum()/(n-nl)
                assert stimulus*side>0 and pooled[a:b].min()>0
                x = (l-h)[a:b]
                signals[a,side] = [stimulus,pooled[a:b].sum(),x.sum(),round(np.clip(.4*x,-1,1).sum(),8)]
        for slot in [30,40,60,70]:
            left,right = [signals[slot,s] for s in [1,-1]]
            common,direction = (left[-1]+right[-1])/2,(left[-1]-right[-1])/2
            result = "correct" if left[-1]>0>right[-1] else ("offset" if direction>0 else "unordered")
            rows.append([seed,slot,"strong" if slot<50 else "weak",*left,*right,common,direction,result])
    return pd.DataFrame(rows,columns=("seed slot kind applied_l pooled_l spikes_l command_l applied_r pooled_r "
                                      "spikes_r command_r common directional result").split())


if __name__=="__main__":
    d = audit()
    print(pd.crosstab(d.slot,d.result))
    print(d[d.kind=="weak"].iloc[:,[0,1,5,6,9,10,11,12,13]].round(2).to_string(index=False))
    d.to_csv("docs/phase2-a43-summary.csv",index=False)
