"""Fixed-input single-cell replay. All internal voltages relative to rest in mV."""
import sys
import numpy as np
import pandas as pd
from matched import SEEDS, groups

A,B = np.exp(-.1/20),np.exp(-.1/5)
C = (A-B)/3


def collect(tag,edges,targets):
    for seed in SEEDS:
        with np.load(f"results/a06-{seed}.npz") as f:
            i,t,roots = f["i"],f["t"],f["roots"]
        np.testing.assert_array_equal(roots[edges.pre_index],edges.pre_root_id)
        keep = np.isin(i,edges.pre_index)
        np.savez_compressed(f"docs/phase2-{tag}-{seed}.npz",i=i[keep],t=t[keep])
    assert set(edges.post_root_id)==set(targets)


def replay(x):
    v = g = 0.
    ready = 0
    ticks = []
    for k,w in enumerate(x):
        if k>=ready:
            v,g = A*v+C*g,B*g
            g += w
        if v>7:
            ticks.append(k)
            ready = k+22
            v = g = 0.
    return np.asarray(ticks,dtype=int)


def events(f,e):
    j = pd.Index(e.pre_index).get_indexer(f["i"])
    t = f["t"]+18
    keep = (j>=0)&(t<100000)
    rows = e.iloc[j[keep]]
    return t[keep],rows.cell_type.to_numpy(),rows.weight_v.to_numpy()*1000


def score(tag,edges,targets,seed):
    with np.load(f"docs/phase2-{tag}-{seed}.npz") as f:
        inputs = [events(dict(f),edges[edges.post_root_id==r]) for r in targets]
    x = np.array([np.bincount(t,w,minlength=100000) for t,_,w in inputs])
    with np.load(f"docs/phase2-a06-{seed}.npz") as f:
        expected = [f["t"][f["root"]==r] for r in targets]
    for a,b in zip(x,expected):
        np.testing.assert_array_equal(replay(a),b)
    deadline = np.setxor1d(*expected).min()
    lead = int(deadline in expected[1])
    first = np.flatnonzero(abs(x[0]-x[1])>1e-10)[0]
    types = sorted(set(k for t,labels,_ in inputs for k in labels[t<deadline]))
    parts = np.zeros((2,len(types),deadline+1))
    v = np.zeros((2,len(types)))
    for side,(t,labels,w) in enumerate(inputs):
        early = t<deadline
        np.add.at(parts[side],(pd.Index(types).get_indexer(labels[early]),t[early]),w[early])
        g = np.zeros(len(types))
        ready = 0
        for k in range(deadline+1):
            if k>=ready:
                v[side],g = A*v[side]+C*g,B*g
                g += parts[side,:,k]
            if k<deadline and k in expected[side]:
                v[side] *= 0
                g *= 0
                ready = k+22
        np.testing.assert_allclose(parts[side].sum(0)[:-1],x[side,:deadline],atol=1e-8,rtol=0)
        vv = gg = 0.
        ready = 0
        for k,w in enumerate(x[side,:deadline+1]):
            if k>=ready:
                vv,gg = A*vv+C*gg,B*gg
                gg += w
            if k<deadline and vv>7:
                ready = k+22
                vv = gg = 0.
        assert abs(vv-v[side].sum())<1e-8
    missed = [not len(replay(x[lead,:deadline+1]-p)) for p in parts[lead]]
    d = pd.DataFrame(dict(seed=seed,source=types,left=v[0],right=v[1],gap=v[0]-v[1],missed=missed))
    return [seed,first,deadline,lead,*v.sum(1),*map(len,expected)],d


def audit(tag,edges,targets):
    rows,details = zip(*(score(tag,edges,targets,s) for s in SEEDS))
    a = pd.DataFrame(rows,columns="seed arrival_tick deadline_tick lead_index left_mv right_mv left_spikes right_spikes".split())
    d = pd.concat(details,ignore_index=True)
    t = d.groupby("source").agg(min_gap=("gap","min"),both=("missed","all"),n=("seed","size"))
    t["both"] &= t.n==2
    return a,d,t[t.n==2].sort_values("min_gap",ascending=False).reset_index()


def run(tag,label,edges):
    targets = groups(SEEDS[0])[label][0][0]
    if "--collect" in sys.argv:
        collect(tag,edges,targets)
    for k,d in zip(["summary","details","rank"],audit(tag,edges,targets)):
        d.to_csv(f"docs/phase2-{tag}-{k}.csv",index=False)
        print(d.head(12).to_string(index=False))
    print(d[d.both])


if __name__=="__main__":
    run("a07","DNa02",pd.read_csv("docs/phase2-a04-inputs.csv"))
