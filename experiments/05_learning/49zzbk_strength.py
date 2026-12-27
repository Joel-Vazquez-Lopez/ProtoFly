"""49zzbk. Fixed-timing sensitivity to positive synaptic strength."""
import numpy as np
import pandas as pd


def records():
    for row in pd.read_csv("docs/49zzw-results.csv").query("offset==0").itertuples():
        assert row.initial==row.history%2
        with np.load(f"results/exp49zzbh_{row.history}_{row.arm}.npz") as r:
            d = dict(r)
        for j,mid in enumerate(d["root"]):
            trains = {}
            for i in np.flatnonzero(d["target"]==mid):
                src = d["source"][i]
                times = d["arrivals"][d["spikes"]==src]
                if len(times):
                    assert src not in trains
                    train = np.zeros(9000)
                    np.add.at(train,times,d["w"][i])
                    trains[src] = train
            yield mid,row.history,int(row.delivered),d["v"][j],d["g"][j],trains


def integrate(v0,g0,kicks):
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    x,y = v0+52,g0
    trace = np.empty(len(kicks))
    for t,k in enumerate(kicks):
        x,y = a*x+(a-b)*(y+k)/3,b*(y+k)
        trace[t] = x-52
    return trace


def first(trace):
    hits = np.flatnonzero(trace>-45)
    return int(hits[0]) if hits.size else -1


def measure(v,g,trains):
    pos,neg = np.zeros((2,len(v)-1))
    for train in trains.values():
        if train.max()>0:
            pos += train
        else:
            neg += train
    def run(f):
        return integrate(v[0],g[0],neg+f*pos)
    base = run(1)
    error = abs(base-v[1:]).max()
    assert error<=1e-6 and first(base)==-1
    gain = integrate(-52,0,pos)+52
    use = gain>0
    ratio = np.inf
    if use.any():
        ratio = 1+np.min((-45-base[use])/gain[use])
        assert first(run(ratio*(1-1e-7)))==-1 and first(run(ratio*(1+1e-7)))>=0
    return error,ratio,first(run(2)),first(run(4))


def passes(hit,other):
    return hit.sum()>=7 and min(hit[i::2].sum() for i in [0,1])>=3 and not other.any()


def summary(d):
    rows = []
    for mid,group in d.groupby("mid"):
        e,s = (group[group.sugar==i].sort_values("history") for i in [0,1])
        assert e.history.tolist()==s.history.tolist()==list(range(8))
        for factor in [2,4]:
            a,b = (g[f"step{factor}"].to_numpy()>=0 for g in [s,e])
            rows.append([mid,factor,a.sum(),b.sum(),passes(a,b),passes(b,a),
                         *[f(g.ratio) for g in [s,e] for f in [np.min,np.median,np.max]]])
    return pd.DataFrame(rows,columns=("mid factor sugar empty sugar_pass empty_pass sugar_min sugar_median "
                                     "sugar_max empty_min empty_median empty_max").split())


if __name__=="__main__":
    d = pd.DataFrame([[mid,h,s,*measure(v,g,trains)] for mid,h,s,v,g,trains in records()],
                     columns="mid history sugar error ratio step2 step4".split())
    out = summary(d)
    print(out.to_string(index=False))
    print("error",d.error.max(),"finite",np.isfinite(d.ratio).sum())
    d.to_csv("docs/49zzbk-windows.csv",index=False)
    out.to_csv("docs/49zzbk-summary.csv",index=False)
