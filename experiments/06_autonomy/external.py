"""A18. Signature of external input to the six steering source pairs."""
import sys
import pandas as pd
import numpy as np
from matched import groups,TYPES,SEEDS

BASE = "docs/phase2-a18-"


def collect():
    path = "../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv"
    ann = pd.read_csv(path,sep="\t",usecols=["root_id","cell_type"])
    e = pd.read_csv("docs/phase2-a16-inputs.csv")
    ann[ann.root_id.isin(e.pre_root_id)].to_csv(BASE+"names.csv",index=False)


def audit():
    names = pd.read_csv(BASE+"names.csv").set_index("root_id").cell_type
    e = pd.read_csv("docs/phase2-a16-inputs.csv")
    summary = pd.read_csv("docs/phase2-a16-summary.csv").set_index(["seed","source"])
    e = e[~e.pre_root_id.isin(e.post_root_id)].copy()
    e["source"] = e.pre_root_id.map(names).fillna("untyped")
    frames = []
    for seed in SEEDS:
        ratios = {}
        g = groups(seed)
        for k in TYPES:
            p,sign = g[k]
            row = summary.loc[seed,k]
            orient = e.post_root_id.map(dict(zip(p[0],[sign,-sign]))).fillna(0)
            mass = orient*e.sign*e.syn_count*e[str(seed)]
            assert mass.sum()+row.internal==row.total and row.total>0
            ratios[k] = mass.groupby(e.source).sum()/row.total
        d = pd.DataFrame(ratios)
        d["mean_ratio"] = d.mean(axis=1)
        d["positive"] = (d[TYPES]>0).sum(axis=1)
        d["seed"] = seed
        frames.append(d)
    d = pd.concat(frames).reset_index()
    r = d.groupby("source")[["mean_ratio","positive"]].min().sort_values("mean_ratio",ascending=False).reset_index()
    r["flag"] = (r.source!="untyped")&(r.mean_ratio>=.1)&(r.positive>=3)
    return d,r


if __name__=="__main__":
    if "--collect" in sys.argv:
        collect()
    d,r = audit()
    print(r.head(12),d[d.source.isin(r.head(4).source)].round(3).to_string(index=False),sep="\n")
    d.to_csv(BASE+"ratios.csv",index=False)
    r.to_csv(BASE+"rank.csv",index=False)
