"""A30. Recurrent DNg100 pair with recorded external arrivals."""
import pandas as pd
import numpy as np
from arrival import A,B,C
from restore import streams,GE,HELD,SEEDS,groups,walk


def pair(d,roots,edges):
    x = []
    for r in roots:
        a = d[d.post_root_id==r]
        x.append(np.bincount(a.tick,a.mass*.275,minlength=50018))
    links = edges[edges.pre_root_id.isin(roots)].set_index("pre_root_id")
    np.testing.assert_array_equal(links.loc[roots].post_root_id,roots[::-1])
    weight = (links.loc[roots].syn_count*.275).tolist()
    v,g,ready = [0.,0.],[0.,0.],[0,0]
    spikes = [[],[]]
    for k in range(50000):
        for j in (0,1):
            if k<ready[j]:
                continue
            v[j],g[j] = A*v[j]+C*g[j],B*g[j]+x[j][k]
            if v[j]>7:
                spikes[j].append(k)
                ready[j] = k+22
                v[j] = g[j] = 0.
                x[1-j][k+18] += weight[j]
    return spikes


def audit(late=False):
    edges = pd.read_csv("docs/phase2-a28-inputs.csv")
    rows = []
    for seed,order in zip(HELD,SEEDS):
        roots = groups(order)["DNg100"][0][0]
        d = streams(seed)
        d = d[~d.pre_root_id.isin(roots)]
        change = d.source=="DNbe003"
        early = d[change&d.tick.between(5000,14999)].copy()
        early.tick += 35000
        rebuilt = pd.concat([d[~(change&(d.tick>=40000))],early])
        for replace,a in [(False,d),(True,rebuilt)]:
            for omit in [False,True]:
                use = a[~(a.pre_root_id.isin(GE)&(a.tick>=(40000 if late else 15000))&omit)]
                out = pair(use,roots,edges)
                if late:
                    assert not use.pre_root_id.isin(roots).any()
                    with np.load(f"docs/phase2-a25-{seed}.npz") as f:
                        for r,ticks in zip(roots,out):
                            np.testing.assert_array_equal(f["t"][(f["root"]==r)&(f["t"]<40000)], [k for k in ticks if k<40000])
                if not (omit or replace):
                    with np.load(f"docs/phase2-a25-{seed}.npz") as f:
                        for r,ticks in zip(roots,out):
                            np.testing.assert_array_equal(f["t"][f["root"]==r],ticks)
                forward = np.bincount(np.array(out[0]+out[1],dtype=int)//500,minlength=100)
                active = walk(forward)
                if late:
                    assert not active[70:80].any()
                final = active[80:]
                first = np.flatnonzero(final)
                ratio = forward[80:].sum()/forward[10:30].sum()
                rows.append([seed,replace,omit,active[30:50].sum(),active[79],
                             first[0]+1 if len(first) else -1,forward[80:].sum(),final.sum(),ratio,
                             final.sum()>=16 and ratio>=.7 and (not late or first[0]<4)])
    return pd.DataFrame(rows,columns="seed replace omit strong_active already_active first_bin forward active ratio passed".split())


if __name__=="__main__":
    import sys
    late = "--late" in sys.argv
    d = audit(late)
    print(d.to_string(index=False))
    d.to_csv(f"docs/phase2-a{31 if late else 30}-summary.csv",index=False)
