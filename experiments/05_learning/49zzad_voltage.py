"""49zzad. Passive pre-threshold recording on the final matched neural pairs."""
from pathlib import Path

import numpy as np
import pandas as pd


def nodes():
    return pd.read_csv("docs/49zzac-input.csv").drop_duplicates("root").reset_index(drop=True)


def attach(brain,roots):
    from brian2 import StateMonitor, mV
    selected = nodes()
    indices = np.searchsorted(roots,selected.root)
    np.testing.assert_array_equal(roots[indices],selected.root)
    mon = StateMonitor(brain.neurons, ["v","g","not_refractory"],record=indices,
                       when="after_groups",order=1)
    brain.net.add(mon)
    return mon, indices, float(brain.DEFAULT_PARAMS["v_th"]/mV)


def simulate(histories,edges,trial,monitor):
    from brian2 import mV,ms
    mon, indices, threshold = monitor
    df = pd.read_csv("docs/49zzw-results.csv",float_precision="round_trip")
    for h in histories:
        dest = Path(f"results/exp49zzad_{h}.npz")
        if dest.exists():
            continue
        rows = df[(df.history==h)&(df.offset==3)]
        assert rows.arm.tolist() == ["move","stay"]
        raw = []
        with np.load(f"results/exp49zzw_{h}.npz") as r:
            for row in rows.itertuples():
                edges.trace = r["traces"][row.trial].copy()
                edges.log.clear()
                edges.whole.clear()
                x,d,s = trial(row.seed,row.layout,row.first,observe_only=True)
                rng = slice(2*row.trial,2*row.trial+2)
                np.testing.assert_array_equal(edges.whole,r["whole"][rng])
                np.testing.assert_array_equal(d,r["diagnostics"][rng])
                np.testing.assert_allclose(s,[row.first_score,row.second_score],rtol=0,atol=1e-7)
                dt = float(mon.clock.dt/ms)
                times = np.rint(np.asarray(mon.t/ms)/dt).astype(int)
                np.testing.assert_array_equal(times,np.arange(round(2000/dt)))
                v = np.asarray(mon.v/mV)
                g = np.asarray(mon.g/mV)
                ready = np.asarray(mon.not_refractory,dtype=bool)
                for slot in (0,1):
                    mask = (times>=round((slot*1000+100)/dt)) & (times<round((slot*1000+1000)/dt))
                    count = ((v[:,mask]>threshold)&ready[:,mask]).sum(1)
                    np.testing.assert_array_equal(count,edges.whole[slot][indices])
                    raw.append(np.stack([v[:,mask],g[:,mask],ready[:,mask]]))
                print(h,row.arm,"exact",dt,flush=True)
        np.savez_compressed(dest, signals=np.stack(raw),dt=dt,threshold=threshold)


def report():
    df = pd.read_csv("docs/49zzw-results.csv")
    selected = nodes()
    output = []
    for h in range(8):
        branches = df[(df.history==h)&(df.offset==3)]
        with np.load(f"results/exp49zzad_{h}.npz") as data:
            threshold,dt = float(data["threshold"]),float(data["dt"])
            assert threshold == -45.
            for j,(v,g,ready) in enumerate(data["signals"]):
                row = branches.iloc[j//2]
                odor = row["first"] ^ (j%2)
                for k,r in enumerate(selected.itertuples()):
                    spikes = ((v[k]>threshold)&(ready[k]>0)).sum()
                    output.append([h,row.arm,row.seed,odor,odor^row.layout,row.sugar==odor,r.root,r.cell,
                                   dt,spikes,v[k].mean(),g[k].mean(),v[k].max(),threshold-v[k].max(),
                                   (v[k]>=threshold-1).mean()])
    data = pd.DataFrame(output,columns=("history arm seed odor side rewarded root cell dt_ms spikes "
                                        "mean_v mean_g peak gap near").split())
    data.to_csv("docs/49zzad-voltage.csv",index=False)
    summary = []
    for (cell,odor),g in data.groupby(["cell","odor"]):
        means = g.pivot(index=["history","side"],columns="rewarded",values="mean_v")
        delta = means[True]-means[False]
        wins = (delta>0).groupby("side").sum()
        assert len(delta)==8 and (g.groupby("side").size()==8).all()
        silent = g.spikes.sum()==0 and g.gap.min()>0
        summary.append([cell,odor,g.spikes.sum(),g.mean_v.mean(),g.mean_g.mean(),g.gap.min(),
                        g.near.mean(),silent,silent and g.gap.min()>=1,delta.mean(),*wins.tolist(),
                        wins.min()>=3 and delta.mean()>=.05])
    out = pd.DataFrame(summary,columns=("cell odor spikes mean_v mean_g min_gap near silent far "
                                       "reward_delta left right consistent").split())
    out.to_csv("docs/49zzad-summary.csv",index=False)
    print(out.round(5).to_string(index=False))


if __name__ == "__main__":
    report()
