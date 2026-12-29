"""Recalculate the A09 comparisons from the recorded spikes."""
from recurrent import SEEDS,MODES,groups
import numpy as np
import pandas as pd


def counts(r,t,p):
    return np.array([np.bincount(t[r==root]//500,minlength=20) for root in p[0]])


def audit():
    rows = []
    edges = pd.read_csv("docs/phase2-a04-inputs.csv")
    for seed in SEEDS:
        g = groups(seed)
        for name,types in MODES.items():
            with np.load(f"docs/phase2-a09-{seed}-{name}.npz") as f:
                r,t,total = f["root"],f["t"],f["total"]
                np.testing.assert_array_equal(f["cut"],edges.loc[edges.cell_type.isin(types),"pre_root_id"])
            assert total.shape==(20,) and t.min()>=0 and t.max()<10000
            l,right = counts(r,t,g["DNa02"][0])
            forward = counts(r,t,g["DNg100"][0]).sum(0)
            target = np.clip(.4*(l-right),-1,1)
            gap = (l-right)[10:].sum()
            steering = l.sum()+right.sum()
            if name=="intact":
                with np.load(f"docs/phase2-a06-{seed}.npz") as h:
                    for k,x in [("root",r),("t",t)]:
                        np.testing.assert_array_equal(h[k][h["t"]<5000],x[t<5000])
                base = gap,target.sum(),steering,forward.sum()
                assert min(base)>0
            scores = [1-abs(gap/base[0]),1-abs(target.sum()/base[1]),steering/base[2],forward.sum()/base[3]]
            halves = [x[s].sum() for s in [slice(10),slice(10,None)] for x in [l,right,forward,total,target]]
            rows.append([seed,name,*halves,*scores,all(a>=b for a,b in zip(scores,[.4,.4,.5,.8]))])
    return pd.DataFrame(rows,columns=("seed mode on_l on_r on_walk on_total on_target off_l off_r off_walk "
                                      "off_total off_target gap_drop target_drop retained forward_retained passed").split())


if __name__=="__main__":
    d = audit()
    print(d.round(3).to_string(index=False))
    d.to_csv("docs/phase2-a09-summary.csv",index=False)
