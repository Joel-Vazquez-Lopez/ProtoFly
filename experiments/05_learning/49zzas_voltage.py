"""49zzas. Native taste relay voltages at physical contact."""
import numpy as np
import pandas as pd


def summary(data):
    rows = []
    for root,g in data.groupby("root"):
        assert len(g)==16
        pairs = g.pivot(index=["history","initial"],columns="sugar",values="mean_mv")
        delta = pairs[1]-pairs[0]
        wins = (delta>0).groupby("initial").sum()
        silent = g.spikes.sum()==0
        signature = silent and delta.mean()>=.1 and wins.sum()>=7 and wins.min()>=3
        rows.append([root,g.cell.iloc[0],g.side.iloc[0],g.spikes.sum(),pairs[0].mean(),pairs[1].mean(),
                     delta.mean(),*wins.tolist(),g.gap.min(),g.near.mean(),signature,g.gap.min()>=1])
    return pd.DataFrame(rows,columns="root cell side spikes empty sugar delta dm1 dm4 gap near signature far".split())


def report():
    df = pd.read_csv("docs/49zzw-results.csv")
    inputs = pd.read_csv("docs/49zzar-summary.csv")
    samples = []
    for h in range(8):
        rows = df[(df.history==h)&(df.offset==0)]
        with np.load(f"results/exp49zzas_{h}.npz") as a:
            np.testing.assert_array_equal(a["roots"],inputs.root)
            assert float(a["threshold"])==-45 and a["v"].shape==(2,9,9000)
            for i,r in enumerate(rows.itertuples()):
                v = a["v"][i]
                samples.append(pd.DataFrame(dict(root=a["roots"],cell=a["types"],side=a["side"],
                    history=h,initial=r.initial,sugar=int(r.delivered),spikes=a["whole"][i,a["indices"]],
                    mean_mv=v.mean(1),peak_mv=v.max(1),gap=-45-v.max(1),near=(v>=-46).mean(1))))
    data = pd.concat(samples,ignore_index=True)
    stats = summary(data)
    np.testing.assert_array_equal(stats.root,inputs.root)
    selected = inputs.net_ok & inputs.silent
    assert selected.sum()==6
    print(stats.round(5).to_string(index=False))
    print("consistent silent relays",stats.signature[selected].sum(),"of 6")
    data.to_csv("docs/49zzas-voltage.csv",index=False)
    stats.to_csv("docs/49zzas-summary.csv",index=False)


if __name__=="__main__":
    report()
