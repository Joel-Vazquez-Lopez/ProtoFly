"""A13. Timing and fixed-input DNg75 omissions."""
import sys
import numpy as np
import pandas as pd
import arrival
import reversal
from matched import groups,SEEDS

BASE = "docs/phase2-a13-"


def audit():
    targets = groups(SEEDS[0])["DNg75"][0][0]
    e = pd.read_csv(BASE+"inputs.csv")
    summary,details,rank = arrival.audit("a13",e,targets)
    results = []
    for seed in SEEDS:
        with np.load(BASE+str(seed)+".npz") as f:
            inputs = [arrival.events(dict(f),e[e.post_root_id==r]) for r in targets]
        k = summary.loc[summary.seed==seed,"arrival_tick"].item()
        first = [",".join(sorted(set(labels[t==k]))) or "-" for t,labels,_ in inputs]
        summary.loc[summary.seed==seed,["first_l","first_r"]] = first
        types = sorted(set(label for _,labels,_ in inputs for label in labels))
        full = [np.bincount(t,w,minlength=100000) for t,_,w in inputs]
        base = np.array([(arrival.replay(x)>=50000).sum() for x in full])
        for name in types:
            counts = []
            for side,(t,labels,w) in enumerate(inputs):
                mask = labels==name
                if not mask.any():
                    counts.append(base[side])
                    continue
                x = full[side]-np.bincount(t[mask],w[mask],minlength=100000)
                counts.append((arrival.replay(x)>=50000).sum())
            drop = 1-abs((counts[0]-counts[1])/(base[0]-base[1]))
            results.append([seed,name,*base,*counts,drop,sum(counts)/sum(base)])
    d = pd.DataFrame(results,columns="seed source base_l base_r left right drop_fraction retained".split())
    # Absence on a seed means removing the type there has no effect.
    t = d.groupby("source").agg(n=("seed","size"),minimum=("drop_fraction","min"),retained=("retained","min"))
    t.loc[t.n<2,"minimum"] = t.loc[t.n<2,"minimum"].clip(upper=0)
    t.loc[t.n<2,"retained"] = t.loc[t.n<2,"retained"].clip(upper=1)
    t["flag"] = (t.minimum>=.5)&(t.retained>=.5)
    return summary,details,d,t.sort_values("minimum",ascending=False).reset_index()


if __name__=="__main__":
    if "--collect" in sys.argv:
        reversal.collect(groups(SEEDS[0])["DNg75"][0][0],BASE)
    for k,d in zip(["summary","details","effects","rank"],audit()):
        d.to_csv(BASE+k+".csv",index=False)
        print(d.head(6).to_string(index=False))
