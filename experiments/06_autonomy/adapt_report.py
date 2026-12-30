"""Score adapted, fully recurrent histories."""
import pandas as pd
import numpy as np
from recovery_report import motor_metrics,bins
from recovery import BASE,HELD,SEEDS,CELLS,groups
from adapt_screen import CB


def score(tag="a34",gains=(0,.25,.5),seeds=HELD):
    rows = []
    for seed,order in zip(seeds,SEEDS):
        g = groups(order)
        for gain in gains:
            with np.load(f"docs/phase2-{tag}-{seed}-{gain}.npz") as f:
                r,t = f["root"],f["t"]
                assert f["gain"]==gain and t.min()>=0 and t.max()<70000
            if not gain and tag=="a34":
                with np.load(BASE+str(seed)+".npz") as h:
                    ids = np.r_[g["DNa02"][0][0],g["DNg100"][0][0],*CELLS.values(),CB]
                    keep = np.isin(h["root"],ids)
                    np.testing.assert_array_equal(t,h["t"][keep])
                    np.testing.assert_array_equal(r,h["root"][keep])
            m = motor_metrics(seed,t,r,g)
            m[-1] = m[-1] and m[1]>=12
            l,right = [bins(t,r,[root]) for root in g["DNa02"][0][0]]
            targets = np.clip(.4*(l-right)[30:50],-1,1).reshape(2,10).sum(1)
            if order==SEEDS[1]:
                targets = targets[::-1]
            final = [bins(t,r,ids)[120:].sum() for ids in [*CELLS.values(),CB]]
            rows.append([*m,gain,*targets,*final,targets[0]>0>targets[1]])
    return pd.DataFrame(rows,columns="seed air before first_bin post1 post2 post3 restart gain left right ge be cb steering".split())


if __name__=="__main__":
    d = score()
    print(d.to_string(index=False))
    d.to_csv("docs/phase2-a34-summary.csv",index=False)


def sensory():
    d = score("a36",(.25,.5))
    edges = pd.read_csv("docs/phase2-a35-inputs.csv")
    names = ["VA6_adPN","lLN2T_c","M_l2PNm16","DNbe007"]
    for i,row in d.iterrows():
        with np.load(f"docs/phase2-a36-{row.seed}-{row.gain}.npz") as f:
            r,t = f["root"],f["t"]
            g = groups(SEEDS[HELD.index(row.seed)])
            for label in names+["DNg100"]:
                ids = g[label][0][0] if label in g else edges.loc[edges.source==label,"pre_root_id"]
                d.loc[i,label] = bins(t,r,ids)[120:].sum()
    d["passed"] = d.restart&d.steering
    return d


if __name__=="__main__":
    import sys
    if "--olf" in sys.argv:
        d = sensory()
        print(d.to_string(index=False))
        d.to_csv("docs/phase2-a36-summary.csv",index=False)
