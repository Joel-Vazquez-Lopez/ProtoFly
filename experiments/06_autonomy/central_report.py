"""Audit central adaptation on paired histories."""
import numpy as np
import pandas as pd
from replication import SEEDS
from recovery import generate
from adapt_report import score
from recovery_report import bins
from matched import groups, SEEDS as PAIR


def audit():
    ref = pd.read_csv("docs/phase2-a39-summary.csv").set_index(["seed","gain"])
    d = pd.concat([score("a41",(.25,),SEEDS[j:j+2]) for j in range(0,8,2)],ignore_index=True)
    for i,row in d.iterrows():
        seed = row.seed
        base = ref.loc[(seed,0)]
        a39 = ref.loc[(seed,.25)]
        with np.load(f"docs/phase2-a41-{seed}-0.25.npz") as f, np.load(f"docs/phase2-a39-{seed}-0.npz") as control:
            assert f["scope"]==1114
            t,r = f["t"],f["root"]
            tick,_ = generate(seed,int(f["n"]),int(f["nl"]))
            np.testing.assert_array_equal(f["applied"],np.bincount(tick//500,minlength=140))
            np.testing.assert_array_equal(f["applied"],control["applied"])
            n = np.count_nonzero(f["pooled"]!=control["pooled"])
        with np.load(f"docs/phase2-a39-{seed}-0.25.npz") as prev:
            d.loc[i,"events_equal"] = bool(np.array_equal(r,prev["root"]) and np.array_equal(t,prev["t"]))
            with np.load(f"docs/phase2-a41-{seed}-0.25.npz") as current:
                d.loc[i,"pooled_equal"] = np.array_equal(current["pooled"],prev["pooled"])
        g = groups(PAIR[i%2])
        l,h = [bins(t,r,[root]) for root in g["DNa02"][0][0]]
        weak = np.clip(.4*(l-h)[60:80],-1,1).reshape(2,10).sum(1)
        if seed%2:
            weak = weak[::-1]
        contrast = base.left-base.right
        ratio = (row.left-row.right)/contrast if contrast>0 else np.nan
        d.loc[i,["weak_l","weak_r","ratio","improvement","antenna_mismatch","delta_walk","delta_contrast"]] = [
            *weak,ratio,row.post3-base.post3,n,row.post3-a39.post3,(row.left-row.right)-(a39.left-a39.right)]
    d["strict"] = d.restart&d.steering&(d.improvement>=10)&~(d.ratio<.75)
    d["weak_correct"] = (d.weak_l>0)&(d.weak_r<0)
    d["resumed"] = (d.air>=12)&(d.before==0)&d.first_bin.between(1,20)
    passed = (d.groupby(d.seed%2).strict.sum().min()>=3 and d.resumed.all() and d.steering.all()
              and d.weak_correct.sum()>=5)
    return d,bool(passed)


if __name__=="__main__":
    d,passed = audit()
    d.to_csv("docs/phase2-a41-summary.csv",index=False)
    print(d.round(3).to_string(index=False),passed)
