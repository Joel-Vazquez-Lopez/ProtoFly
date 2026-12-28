"""Evaluate the specified two-spike rule on archived contacts only."""
from importlib import import_module
import numpy as np
import pandas as pd


def evaluate():
    cm = import_module("49zzcm_omission")
    cm.evaluate()
    cn = import_module("49zzcn_hidden")
    co = import_module("49zzco_fresh")
    rows = []
    for tag in ["ch","ci","cj","cn","co"]:
        stem = "docs/49zz"+tag
        d = pd.read_csv(stem+"-results.csv",float_precision="round_trip")
        if tag in ["ch","ci"]:
            d = d[d.policy==1]
        if tag in ["cn","co"]:
            p = pd.read_csv(stem+"-paths.csv",float_precision="round_trip")
            with np.load(stem+"-replay.npz") as f:
                result = (cn if tag=="cn" else co).audit(d,p,dict(f))
                assert all((result if tag=="cn" else result[1]).values())
        timeouts = (d.contact<0).sum()
        g = d[d.contact>=0]
        sugar = g.stimulus==1
        score = g[["left","right"]].min(axis=1)
        def pairs(mask):
            return set(zip(g.left[mask],g.right[mask]))
        collisions = pairs(sugar)&pairs(~sugar)
        row = [tag,timeouts,sugar.sum(),(~sugar).sum(),score[sugar].min(),score[~sugar].max(),
               (sugar&(g.left==1)&(g.right==1)).sum(),len(collisions)]
        for threshold in [1,2]:
            row.extend([((score>=threshold)&~sugar).sum(),((score<threshold)&sugar).sum()])
        rows.append(row)
    return pd.DataFrame(rows,columns="tag timeouts sugar empty min_sugar max_empty sugar11 collisions fp1 fn1 fp2 fn2".split())


if __name__=="__main__":
    d = evaluate()
    print(d.to_string(index=False))
    d.to_csv("docs/49zzcr-counts.csv",index=False)
