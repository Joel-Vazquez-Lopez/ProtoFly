"""A08. Isolated replay through the sign change and after drive withdrawal."""
import sys
import numpy as np
import pandas as pd
from arrival import SEEDS,groups,events,replay,A,B,C
from matched import TYPES

BASE = "docs/phase2-a08-"


def collect(targets,base=BASE):
    from protofly.connectome.network import build_flywire_network
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    n,s,index,c = build_flywire_network(nd.root_id.tolist(),nd,cd)
    roots = np.array(sorted(index))
    mask = c.post_root_id.isin(targets)&(c.sign!=0)
    e = c.loc[mask].copy()
    e["weight_v"] = s.w_[np.flatnonzero(mask)]
    a = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                    sep="\t",usecols=["root_id","cell_type"]).set_index("root_id")
    e = e.join(a,on="pre_root_id",validate="m:1")
    e["cell_type"] = e.cell_type.fillna("untyped")
    e.to_csv(base+"inputs.csv",index=False)
    for seed in SEEDS:
        with np.load(f"results/a06-{seed}.npz") as f:
            i,t = f["i"],f["t"]
            np.testing.assert_array_equal(f["roots"],roots)
        keep = np.isin(i,e.pre_index)
        np.savez_compressed(base+str(seed)+".npz",i=i[keep],t=t[keep])


def trace(seed,targets,e,cb,f):
    rows = []
    with np.load(BASE+str(seed)+".npz") as h:
        h = dict(h)
    for target in targets:
        t,labels,w = events(h,e[e.post_root_id==target])
        x = np.bincount(t,w,minlength=100000)
        ticks = f["t"][f["i"]==cb.loc[target,"pre_index"]]
        np.testing.assert_array_equal(replay(x),ticks)
        k = ticks[0]
        before = t<k
        lag = k-t[before]
        terms = pd.Series(w[before]*(A**lag-B**lag)/3,index=labels[before]).groupby(level=0).sum()
        v = g = 0.
        for value in x[:k+1]:
            v,g = A*v+C*g,B*g+value
        assert abs(terms.sum()-v)<1e-8 and v>7
        rows.append([seed,cb.loc[target,"side"],cb.loc[target,"syn_count"],len(ticks),
                     k,terms.idxmax(),terms.max(),v])
    return rows


def metrics(l,r):
    diff = np.bincount(l,minlength=100000)-np.bincount(r,minlength=100000)
    cum = diff.cumsum()
    first = np.flatnonzero(cum>0)
    return [len(l),len(r),diff[50000:].sum(),np.clip(.4*diff.reshape(200,500).sum(1),-1,1).sum(),
            first[0] if first.size else -1,np.flatnonzero(cum<=0)[-1]+1 if cum[-1]>0 else -1]


def audit():
    e = pd.read_csv(BASE+"inputs.csv")
    edges = pd.read_csv("docs/phase2-a04-inputs.csv")
    cb = edges[edges.cell_type=="CB0244"].set_index("pre_root_id")
    targets = groups(SEEDS[0])["DNa02"][0][0]
    rows,up = [],[]
    for seed in SEEDS:
        with np.load(f"docs/phase2-a07-{seed}.npz") as f:
            f = dict(f)
        up.extend(trace(seed,cb.index,e,cb,f))
        inputs = [events(f,edges[edges.post_root_id==r]) for r in targets]
        for name in ["intact",*TYPES,"CB0244","six"]:
            spikes = []
            for t,labels,w in inputs:
                keep = ~np.isin(labels,TYPES if name=="six" else [name])
                spikes.append(replay(np.bincount(t[keep],w[keep],minlength=100000)))
            if name=="intact":
                with np.load(f"docs/phase2-a06-{seed}.npz") as h:
                    for side,r in enumerate(targets):
                        np.testing.assert_array_equal(spikes[side],h["t"][h["root"]==r])
                base = metrics(*spikes)
            m = metrics(*spikes)
            rows.append([seed,name,*m,1-abs(m[2]/base[2]),1-abs(m[3]/base[3]),sum(m[:2])/sum(base[:2])])
    a = pd.DataFrame(rows,columns="seed omit left right post_gap target_sum first_tick permanent_tick gap_drop target_drop retained".split())
    b = pd.DataFrame(up,columns="seed side contacts spikes first_tick source contribution_mv voltage_mv".split())
    t = a.groupby("omit")[["gap_drop","target_drop","retained"]].min().sort_values("gap_drop",ascending=False)
    t["passed"] = (t.gap_drop>=.4)&(t.target_drop>=.4)&(t.retained>=.5)
    return a,b,t.reset_index()


if __name__=="__main__":
    if "--collect" in sys.argv:
        e = pd.read_csv("docs/phase2-a04-inputs.csv")
        collect(e[e.cell_type=="CB0244"].pre_root_id.tolist())
    for name,d in zip(["summary","trace","rank"],audit()):
        print(d.round(4).to_string(index=False))
        d.to_csv(BASE+name+".csv",index=False)
