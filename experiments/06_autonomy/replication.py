"""A39. Seed-specific outputs, paired scoring and prespecified order checks."""
from pathlib import Path
import sys
import pandas as pd
from recovery import simulate
from restart import neural,GAINS

SEEDS = list(range(639001,639009))


def audit():
    d = pd.concat([neural("a39",SEEDS[i:i+2]) for i in range(0,8,2)],ignore_index=True)
    d["left_first"] = d.seed%2==1
    d["strict"] = d.passed&~d.loss
    d["resumed"] = (d.before==0)&d.first_bin.between(1,20)&(d.air>=12)
    d["weak_correct"] = (d.weak_l>0)&(d.weak_r<0)
    a = d[d.gain>0]
    assert len(a)==8 and a.seed.nunique()==8
    return d,bool(a.strict.sum()>=6 and a.groupby("left_first").strict.sum().min()>=3)


if __name__=="__main__":
    if sys.argv[1]=="score":
        d,passed = audit()
        print(d.round(3).to_string(index=False),passed)
        d.to_csv("docs/phase2-a39-summary.csv",index=False)
    else:
        seed = int(sys.argv[1])
        assert seed in SEEDS
        if not all(Path(f"docs/phase2-a39-{seed}-{g}.npz").exists() for g in GAINS):
            simulate(seed,GAINS,"a39")
