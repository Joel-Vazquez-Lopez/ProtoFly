"""49zzbj. Preserve each positive source's interspike intervals."""
import numpy as np
import pandas as pd


def peak(times, weight):
    n = np.arange(1,10001)
    kernel = (np.exp(-n*.1/20)-np.exp(-n*.1/5))/3
    assert np.argmax(kernel)<1000
    trace = np.zeros(len(n))
    for t in times:
        trace[t:] += weight*kernel[:len(n)-t]
    return trace.max()


def main():
    bounds = pd.read_csv("docs/49zzbi-windows.csv").set_index(["mid","history","sugar"])
    trials = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    rows, parts = [], []
    for row in trials.itertuples():
        with np.load(f"results/exp49zzbh_{row.history}_{row.arm}.npz") as r:
            d = dict(r)
        for mid in d["root"]:
            key = (mid,row.history,int(row.delivered))
            ref = bounds.loc[key]
            values = {}
            total = 0.
            for i in np.flatnonzero((d["target"]==mid)&(d["w"]>0)):
                src = d["source"][i]
                times = d["arrivals"][d["spikes"]==src]
                if not len(times):
                    continue
                assert src not in values
                values[src] = peak(times,d["w"][i])
                total += len(times)*d["w"][i]
                parts.append([*key,src,d["cell"][i],len(times),d["w"][i],values[src]])
            np.testing.assert_allclose(total,ref.total)
            gap = 7-ref.initial-sum(values.values())
            assert ref.aligned_gap-1e-6<=gap<=ref.timed_gap+1e-6
            best = min(values,key=lambda x:(-values[x],x)) if values else -1
            rows.append([*key,len(values),gap,best,values[best]/sum(values.values()) if values else 0])
    data = pd.DataFrame(rows,columns="mid history sugar active gap strongest share".split())
    sources = pd.DataFrame(parts,columns="mid history sugar source cell events weight peak".split())
    print(data.assign(over=data.gap<0).groupby(["mid","sugar"]).agg(
        {"active":["min","max"],"gap":["min","max"],"over":"sum","share":"mean"}))
    print(sources[sources.mid==720575940613361010].groupby(["source","cell"]).peak.sum().sort_values().tail())
    data.to_csv("docs/49zzbj-windows.csv",index=False)
    sources.to_csv("docs/49zzbj-sources.csv",index=False)


if __name__ == "__main__":
    main()
