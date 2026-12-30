"""A35. Direct upstream arrival accounting and dependence."""
import sys
import pandas as pd
import numpy as np
from adapt_screen import collect,inputs,drive,neuron,HELD

BASE = "docs/phase2-a35-"


def targets():
    e = pd.read_csv("docs/phase2-a32-inputs.csv")
    return {name:e[e.source==name].pre_root_id.unique().tolist() for name in ["AL-AST1","PLP096","CB0543"]}


def audit():
    e = pd.read_csv(BASE+"inputs.csv")
    rows,summary,ranks = [],[],[]
    for label,ids in targets().items():
        assert len(ids)==2
        changes,records = {},{}
        for seed in HELD:
            actual,arr = inputs(e,seed,ids,BASE)
            records[seed] = arr
            mass = []
            with np.load(f"docs/phase2-a32-{seed}.npz") as f:
                pooled = f["pooled"]
            for root,(tick,ev) in arr.items():
                np.testing.assert_array_equal(neuron(drive((tick,ev))),actual[root])
                diff = (tick>=40000)/3-((tick>=5000)&(tick<15000))
                mass.append(pd.DataFrame(dict(source=ev.source.to_numpy(),recurrent=ev.pre_root_id.isin(ids).to_numpy(),
                                              change=diff*ev.syn_count.to_numpy()*(ev.sign.to_numpy()>0))))
            changes[str(seed)] = pd.concat(mass).groupby(["source","recurrent"]).change.sum()
            for k in [10,80,100,120]:
                n = sum(((a>=k*500)&(a<(k+20)*500)).sum() for a in actual.values())
                summary.append([seed,label,k,n,pooled[k:k+20].sum()])
        r = pd.DataFrame(changes).fillna(0)
        r["minimum"] = r.min(axis=1)
        r["target"] = label
        r = r.sort_values("minimum",ascending=False).reset_index()
        ranks.append(r)
        top = r.loc[(r.source!="untyped")&(r.minimum>0),"source"].drop_duplicates().head(2).tolist()
        for seed,arr in records.items():
            for omit in [[],*[ [k] for k in top ],top]:
                n = sum((neuron(drive(x,omit=omit))>=60000).sum() for x in arr.values())
                if not omit:
                    base = n
                rows.append([seed,label,"+".join(omit) or "intact",n,1-n/base if base else np.nan])
    return (pd.DataFrame(summary,columns="seed target start_bin spikes antennal".split()),
            pd.concat(ranks,ignore_index=True),pd.DataFrame(rows,columns="seed target omit spikes drop".split()))


if __name__=="__main__":
    if "--collect" in sys.argv:
        collect(sum(targets().values(),[]),BASE)
    for k,d in zip(["summary","rank","effects"],audit()):
        print((d.groupby("target").head(5) if k=="rank" else d).round(3).to_string(index=False))
        d.to_csv(BASE+k+".csv",index=False)
