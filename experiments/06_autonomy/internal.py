"""A17. Sign-specific removal within the twelve-source subnetwork."""
import sys
import pandas as pd
import numpy as np
from matched import groups,TYPES,SEEDS
from late_routes import simulate,audit as branch_audit

MODES = ["intact","positive","negative","all"]


def select(mode):
    e = pd.read_csv("docs/phase2-a16-internal.csv")
    assert len(e)==39
    e["weight_v"] = e.sign*e.syn_count*.000275
    if mode=="intact":
        return []
    if mode!="all":
        e = e[e.sign==(1 if mode=="positive" else -1)]
    return list(e.itertuples())


def audit():
    a = branch_audit("a17",MODES,select)
    a["supports"] = (a.gap_drop>=.3)&(a.target_drop>=.3)
    for j,row in a.iterrows():
        g = groups(row.seed)
        with np.load(f"docs/phase2-a17-{row.seed}-{row['mode']}.npz") as f:
            r = f["root"][f["t"]>=5000]
        for label in TYPES:
            p,sign = g[label]
            a.loc[j,label] = sign*((r==p[0,0]).sum()-(r==p[0,1]).sum())
    return a


if __name__=="__main__":
    if sys.argv[1]=="score":
        a = audit()
        print(a.round(3).to_string(index=False))
        a.to_csv("docs/phase2-a17-summary.csv",index=False)
    else:
        simulate(int(sys.argv[1]),"a17",MODES,select)
