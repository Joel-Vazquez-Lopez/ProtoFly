"""A16. Compare persistent activity with directional sensitivity and internal recurrence."""
import sys
import pandas as pd
import numpy as np
from matched import SEEDS,TYPES,groups
from recurrent_report import counts

BASE = "docs/phase2-a16-"


def collect():
    from protofly.connectome.network import build_flywire_network
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    n,s,index,c = build_flywire_network(nd.root_id.tolist(),nd,cd)
    roots = np.array(sorted(index))
    ids = np.concatenate([groups(SEEDS[0])[k][0].ravel() for k in TYPES])
    e = c[c.post_root_id.isin(ids)&(c.sign!=0)].copy()
    for seed in SEEDS:
        with np.load(f"results/a06-{seed}.npz") as f:
            np.testing.assert_array_equal(roots,f["roots"])
            e[str(seed)] = np.bincount(f["i"][f["t"]>=50000],minlength=len(roots))[e.pre_index]
    e.to_csv(BASE+"inputs.csv",index=False)


def audit():
    e = pd.read_csv(BASE+"inputs.csv")
    direct = pd.read_csv("docs/phase2-a04-inputs.csv")
    internal = e.pre_root_id.isin(e.post_root_id)
    rows = []
    for seed in SEEDS:
        g = groups(seed)
        for k in TYPES:
            p,sign = g[k]
            d = direct[direct.cell_type==k].set_index("pre_root_id").loc[p[0]]
            assert len(d)==2 and (d.sign==sign).all()
            np.testing.assert_array_equal(d.post_root_id,g["DNa02"][0][0])
            weights = d.syn_count.to_numpy()*[sign,-sign]
            values = []
            for name in ["a09-"+str(seed)+"-intact","a10-"+str(seed)+"-intact-left","a10-"+str(seed)+"-intact-right"]:
                with np.load("docs/phase2-"+name+".npz") as f:
                    values.append(weights@counts(f["root"],f["t"],p)[:,10:])
            with np.load(f"docs/phase2-a06-{seed}.npz") as f:
                r,t = f["root"],f["t"]
            bins = np.array([np.bincount(t[r==root]//10000,minlength=10)[5:] for root in p[0]])
            for root,b in zip(p[0],bins):
                assert (e.loc[e.pre_root_id==root,str(seed)]==b.sum()).all()
            air,l,h = [v.sum() for v in values]
            keep = (values[0]>0).sum()
            positive_seconds = ((weights@bins)>0).sum()
            drive = []
            for sub in [e[internal],e]:
                mass = sub.syn_count*sub.sign*sub[str(seed)]
                drive.append(sign*(mass[sub.post_root_id==p[0,0]].sum()-mass[sub.post_root_id==p[0,1]].sum()))
            rows.append([seed,k,air,l,h,(l-h)/2,(l+h)/2,keep,positive_seconds,*drive])
    a = pd.DataFrame(rows,columns="seed source air high_l high_r direction common positive_bins positive_seconds internal total".split())
    a["persistent"] = (a.positive_bins>=8)&(a.positive_seconds==5)
    a["selective"] = a.persistent&(a.direction.abs()<=.25*a.air)
    rank = a.groupby("source")[["air","persistent","selective"]].min().sort_values("air",ascending=False)
    return a,rank.reset_index(),e[internal].reset_index(drop=True)


if __name__=="__main__":
    if "--collect" in sys.argv:
        collect()
    a,b,c = audit()
    for name,d in zip(["summary","rank","internal"],[a,b,c]):
        d.to_csv(BASE+name+".csv",index=False)
    print(a.to_string(index=False),b,a.groupby("seed")[["air","high_l","high_r"]].sum(),len(c),sep="\n")
