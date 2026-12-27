"""49zzaw. Fixed-event replay to first threshold crossing only."""
from importlib import import_module

import numpy as np
import pandas as pd

balance = import_module("49zzav_balance")
PAIR = {720575940610964946,720575940630864847}
TARGET = 720575940617630182


def first_crossing(v0,g0,events):
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    x,y = v0+52,g0
    peak = -np.inf
    for i,kick in enumerate(events):
        x,y = a*x+(a-b)/3*(y+kick),b*(y+kick)
        if x>7:
            return (i-2000)/10,np.nan
        peak = max(peak,x)
    return np.nan,7-peak


def collect():
    df = pd.read_csv("docs/49zzw-results.csv")
    nodes = pd.read_csv("docs/49zzas-summary.csv")
    rows,events = [],[]
    for row in df[df.offset==0].itertuples():
        with np.load(f"results/exp49zzaw_{row.history}_{row.arm}.npz") as r:
            d = dict(r)
        np.testing.assert_array_equal(nodes.root,d["root"])
        for j,node in nodes[nodes.signature].iterrows():
            v,g = d["v"][j],d["g"][j]
            silent = d["ready"][j].all() and v.max()<=-45
            parts = np.zeros((3,12000))
            for k in np.flatnonzero(d["target"]==node.root):
                src,w = d["source"][k],d["w"][k]
                channel = 0 if w>=0 else 1 if src in PAIR else 2
                times = d["arrivals"][d["spikes"]==src]
                np.add.at(parts[channel],times,w)
            err = balance.reconstruct(v,g,parts.sum(0))[0] if silent else np.nan
            rows.append([node.root,node.cell,node.side,row.history,row.initial,int(row.delivered),
                         v[0],g[0],silent,err])
            events.append(parts)
    obs = pd.DataFrame(rows,columns="root cell side history initial sugar v0 g0 silent error".split())
    return obs,np.stack(events)


def replay(obs,events):
    valid = (obs.silent & (obs.error<=1e-6)).groupby(obs.root).transform("all")
    results = []
    for i,r in obs[valid].iterrows():
        for mode in (["pair","all"] if r.root==TARGET else ["all"]):
            incoming = events[i,0] if mode=="all" else events[i,0]+events[i,2]
            t,gap = first_crossing(r.v0,r.g0,incoming)
            results.append([i,r.root,r.cell,r.side,mode,r.history,r.initial,r.sugar,t,gap])
    return pd.DataFrame(results,columns="row root cell side mode history initial sugar time_ms gap_mv".split())


def summarize(results):
    rows = []
    for (root,mode),g in results.groupby(["root","mode"]):
        times = g.pivot(index=["history","initial"],columns="sugar",values="time_ms")
        assert len(times)==8
        win = times[0].isna() & times[1].ge(0)
        by_initial = win.groupby("initial").sum()
        rows.append([root,g.cell.iloc[0],g.side.iloc[0],mode,times[0].notna().sum(),
                     times[1].notna().sum(),(times<0).any(axis=1).sum(),*by_initial.tolist(),
                     win.sum(),win.sum()>=7 and by_initial.min()>=3,g.gap_mv.min()])
    return pd.DataFrame(rows,columns=("root cell side mode empty_cross sugar_cross pre_cross "
                                     "dm1 dm4 successes passed closest_silent_gap").split())


if __name__=="__main__":
    obs,events = collect()
    results = replay(obs,events)
    stats = summarize(results)
    print("error",obs.error.max(),"included",results.root.nunique())
    print(stats.round(5).to_string(index=False))
    obs.to_csv("docs/49zzaw-states.csv",index=False)
    np.savez_compressed("docs/49zzaw-events.npz",events=events)
    results.to_csv("docs/49zzaw-crossings.csv",index=False)
    stats.to_csv("docs/49zzaw-summary.csv",index=False)
