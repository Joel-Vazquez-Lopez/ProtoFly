"""A29. Replace selected arrival streams in isolated replay only."""
import sys
import pandas as pd
import numpy as np
from forward_trace import GE,HELD,SEEDS,groups,replay,walk

BASE = "docs/phase2-a29-"


def collect():
    path = "../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv"
    ann = pd.read_csv(path,sep="\t",usecols=["root_id","cell_type"])
    e = pd.read_csv("docs/phase2-a28-inputs.csv")
    ann[ann.root_id.isin(e.pre_root_id)].to_csv(BASE+"names.csv",index=False)


def streams(seed):
    e = pd.read_csv("docs/phase2-a28-inputs.csv")
    labels = pd.read_csv(BASE+"names.csv").set_index("root_id").cell_type
    with np.load(f"docs/phase2-a28-{seed}.npz") as f:
        i,t = f["i"],f["t"]+18
    d = pd.DataFrame(dict(pre_index=i,tick=t)).merge(e,on="pre_index")
    d = d[d.tick<50000].copy()
    d["source"] = d.pre_root_id.map(labels).fillna("untyped")
    d["mass"] = d.syn_count*d.sign
    return d


def audit():
    reference = pd.read_csv("docs/phase2-a28-summary.csv")
    baseline = reference[~reference.omit].set_index(["seed","epoch"])
    drops = {}
    for seed in HELD:
        d = streams(seed)
        pos = d[d.mass>0]
        before = pos[pos.tick.between(5000,14999)].groupby("source").mass.sum()
        after = pos[pos.tick>=40000].groupby("source").mass.sum()
        for epoch,col in [("air",before),("return",after)]:
            assert col.sum()/20==baseline.loc[seed,epoch].positive_per_bin
        drops[str(seed)] = before.subtract(after,fill_value=0)
    rank = pd.DataFrame(drops).fillna(0)
    fraction = rank.sum()
    rank["minimum"] = rank.min(axis=1)
    rank = rank.sort_values("minimum",ascending=False,kind="stable")
    eligible = rank[(rank.minimum>0)&(rank.index!="untyped")]
    hits = (eligible[fraction.index].cumsum().div(fraction)>=.5).all(axis=1)
    assert hits.any(), "No prefix meets the threshold"
    selected = eligible.index[:np.flatnonzero(hits)[0]+1]
    rank["selected"] = rank.index.isin(selected)
    results = []
    for seed,order in zip(HELD,SEEDS):
        d = streams(seed)
        change = d.source.isin(selected)&(d.mass>0)
        early = d[change&d.tick.between(5000,14999)].copy()
        early.tick += 35000
        rebuilt = pd.concat([d[~(change&(d.tick>=40000))],early])
        for replace,a in [(False,d),(True,rebuilt)]:
            for omit in [False,True]:
                use = a[~(a.pre_root_id.isin(GE)&(a.tick>=15000)&omit)]
                forward = np.zeros(100,dtype=int)
                for root in groups(order)["DNg100"][0][0]:
                    x = use[use.post_root_id==root]
                    out = replay(np.bincount(x.tick,x.mass*.275,minlength=50000))
                    forward += np.bincount(out//500,minlength=100)
                n = forward[80:].sum()
                active = walk(forward)[80:].sum()
                if not replace:
                    ref = reference[(reference.seed==seed)&(reference.omit==omit)&(reference.epoch=="return")].iloc[0]
                    assert n==ref.forward and active==ref.active
                ratio = n/forward[10:30].sum()
                results.append([seed,replace,omit,n,active,ratio,active>=16 and ratio>=.7])
    return rank.reset_index(),pd.DataFrame(results,columns="seed replace omit forward active retained passed".split())


if __name__=="__main__":
    if "--collect" in sys.argv:
        collect()
    for k,d in zip(["rank","summary"],audit()):
        print(d.head(12).to_string(index=False))
        d.to_csv(BASE+k+".csv",index=False)
