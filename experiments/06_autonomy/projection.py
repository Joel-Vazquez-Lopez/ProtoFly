"""A14 paired BPN emissions and direct signed reach onto DNg75."""
import numpy as np
import pandas as pd
from matched import SEEDS,groups,pairs


def audit():
    e = pd.read_csv("docs/phase2-a13-inputs.csv")
    times = pd.read_csv("docs/phase2-a13-summary.csv").set_index("seed")
    rows = []
    for seed in SEEDS:
        p = pairs(seed)
        targets = groups(seed)["DNg75"][0][0]
        k = times.loc[seed,"arrival_tick"]-18
        with np.load(f"docs/phase2-a06-{seed}.npz") as f:
            r,t = f["root"],f["t"]
        with np.load(f"docs/phase2-a13-{seed}.npz") as h:
            sources = h["i"][h["t"]==k]
        hits = e[e.pre_index.isin(sources)]
        assert set(sources)==set(hits.pre_index)
        assert set(hits.pre_root_id)<=set(p.ravel())
        for j,(a,b) in enumerate(p):
            x,y = t[r==a],t[r==b]
            sub = e[e.pre_root_id.isin([a,b])]
            l,right = [(sub.sign*sub.syn_count)[sub.post_root_id==z].sum() for z in targets]
            at_first = bool(len(sub) and (k in x or k in y))
            rows.append([seed,j,a,b,len(x),len(y),np.array_equal(x,y),l,right,k,at_first])
    d = pd.DataFrame(rows,columns="seed stream root_l root_r spikes_l spikes_r exact w_l w_r emission_tick contributes".split())
    return d


if __name__=="__main__":
    d = audit()
    print(d[d.contributes].to_string(index=False))
    print(d.groupby("seed").exact.sum())
    print(d[~d.exact].to_string(index=False))
    d.to_csv("docs/phase2-a14-summary.csv",index=False)
