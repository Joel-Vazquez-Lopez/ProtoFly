"""49zzbi. Fixed positive timing and maximally aligned impulse bounds."""
import numpy as np
import pandas as pd


def bound(v0, g0, positive, measured):
    n = np.arange(1,len(positive)+1)
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    kernel = (a**n-b**n)/3
    x,y = max(v0+52,0), max(g0,0)
    initial = (x*a**n+y*kernel).max()
    ceiling = initial+positive.sum()*kernel.max()
    best = -np.inf
    first = -1
    for t,k in enumerate(positive):
        x,y = a*x+(a-b)*(y+k)/3,b*(y+k)
        assert measured[t]+52<=x+1e-6 and x<=ceiling+1e-6
        best = max(best,x)
        if x>7:
            first = t
            break
    return first,7-best,7-ceiling,initial,positive.sum()


def main():
    obs = pd.read_csv("docs/49zzbh-windows.csv").set_index(["mid","history","sugar"])
    trials = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    rows = []
    for row in trials.itertuples():
        with np.load(f"results/exp49zzbh_{row.history}_{row.arm}.npz") as r:
            d = dict(r)
        for j,mid in enumerate(d["root"]):
            key = (mid,row.history,int(row.delivered))
            v = d["v"][j]
            np.testing.assert_allclose([v[1:].mean(),v[1:].max()],obs.loc[key,["mean_v","peak"]],
                                       rtol=0,atol=1e-6)
            positive = np.zeros(9000)
            for i in np.flatnonzero((d["target"]==mid)&(d["w"]>0)):
                times = d["arrivals"][d["spikes"]==d["source"][i]]
                np.add.at(positive,times,d["w"][i])
            rows.append([*key,*bound(v[0],d["g"][j,0],positive,v[1:])])
    data = pd.DataFrame(rows,columns="mid history sugar first_step timed_gap aligned_gap initial total".split())
    assert len(data)==112 and data.set_index(["mid","history","sugar"]).index.is_unique
    print(data.groupby(["mid","sugar"])[["timed_gap","aligned_gap"]].min())
    print(data.assign(possible=data.aligned_gap<0).groupby(["mid","sugar"]).possible.sum())
    data.to_csv("docs/49zzbi-windows.csv",index=False)


if __name__ == "__main__":
    main()
