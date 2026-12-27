"""49zzbh. Reconstruct timed input and quantify proximity to threshold."""
from importlib import import_module

import numpy as np
import pandas as pd

reconstruct = import_module("49zzav_balance").reconstruct


def reliable(mask):
    return mask.sum()>=7 and min(mask[i::2].sum() for i in [0,1])>=3


def summarize(data):
    paths = pd.read_csv("docs/49zzbf-paths.csv").query("condition=='sugar'")
    selected = pd.read_csv("docs/49zzbg-summary.csv").query("passed").sort_values(["net","mid"],ascending=[False,True])
    primary = set(selected.drop_duplicates("side").mid)
    rows = []
    for node in selected.itertuples():
        g = data[data.mid==node.mid].sort_values("history")
        e,s = (g[g.sugar==i].reset_index(drop=True) for i in [0,1])
        assert e.history.tolist()==s.history.tolist()==list(range(8))
        delta = s-e
        signal = (reliable(delta.mean_v>0) and reliable(delta.peak>0)
                  and delta.mean_v.mean()>=.1 and delta.peak.mean()>=.25)
        close = reliable(s.peak>=-46) and not (e.peak>=-46).any()
        targets = paths.loc[paths.mid==node.mid,"pam"].nunique()
        rows.append([node.mid,node.cell,node.side,node.mid in primary,targets,delta.mean_v.mean(),
                     delta.peak.mean(),(delta.mean_v>0).sum(),(delta.peak>0).sum(),
                     -45-s.peak.max(),-45-e.peak.max(),(s.peak>=-46).sum(),(e.peak>=-46).sum(),
                     signal,close,delta.state.mean(),delta.positive.mean(),delta.negative.mean()])
    return pd.DataFrame(rows,columns=("mid cell side primary targets mean_gain peak_gain mean_wins peak_wins "
        "sugar_gap empty_gap sugar_close empty_close signal close state positive negative").split())


def main():
    trials = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    selected = pd.read_csv("docs/49zzbg-summary.csv").query("passed").sort_values("mid")
    obs = []
    for row in trials.itertuples():
        assert row.initial==row.history%2
        with np.load(f"results/exp49zzbh_{row.history}_{row.arm}.npz") as r:
            d = dict(r)
        np.testing.assert_array_equal(d["root"],selected.mid)
        assert d["ready"].all() and d["v"].max()<=-45
        times = {s:d["arrivals"][d["spikes"]==s] for s in np.unique(d["spikes"])}
        for j,mid in enumerate(d["root"]):
            v,g = d["v"][j],d["g"][j]
            kicks = np.zeros((2,9000))
            for i in np.flatnonzero(d["target"]==mid):
                w = d["w"][i]
                np.add.at(kicks[int(w<0)],times.get(d["source"][i],[]),w)
            error,state,kernel = reconstruct(v,g,kicks.sum(0))
            assert error<=1e-6
            pos,neg = kicks@kernel
            np.testing.assert_allclose(state+pos+neg,v[1:].mean()+52,rtol=0,atol=1e-6)
            obs.append([mid,row.history,int(row.delivered),v[1:].mean(),v[1:].max(),error,state,pos,neg])
    data = pd.DataFrame(obs,columns="mid history sugar mean_v peak error state positive negative".split())
    out = summarize(data)
    print(out.to_string(index=False))
    print("worst",data.error.max())
    data.to_csv("docs/49zzbh-windows.csv",index=False)
    out.to_csv("docs/49zzbh-summary.csv",index=False)


if __name__ == "__main__":
    main()
