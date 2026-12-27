"""One-update retention test on fixed 49zzw histories."""
from pathlib import Path
import numpy as np
import pandas as pd


def conditions(h, center):
    df = pd.read_csv("docs/49zzw-results.csv")
    df = df[df.history == h]
    with np.load(f"results/exp49zzw_{h}.npz") as r:
        for context, rows in enumerate([df[df.episode == 6], df[(df.arm == "move") & (df.offset == 1)]]):
            row, = rows.itertuples()
            t = row.trial - 1
            prev = df[df.trial == t].iloc[0]
            assert prev.contact == prev.chosen and prev.episode + 1 == row.episode
            side = r["diagnostics"][2*t:2*t+2,0].astype(int)
            x = r["samples"][t] - center[side]
            i = int(prev["first"]) ^ int(prev.chosen)
            delta = x[i] - x[1-i]
            negative = prev.mn9 < 30
            assert context or negative
            update = (-1 if negative else 1)*(delta/max(1.,np.linalg.norm(delta)))
            hold = r["traces"][t]
            decay = .6*hold
            actual = decay + update
            np.testing.assert_array_equal(actual,r["traces"][t+1])
            modes = dict(actual=actual, retain=hold+update if negative else actual)
            if not context:
                modes.update(hold=hold,decay=decay)
            for draw in range(2):
                seed = 4960000 + 100*h + 10*context + draw
                for mode, trace in modes.items():
                    yield (h,context,draw,seed,mode,row.sugar,row.layout,row.first,int(negative)),trace


def simulate(histories,edges,trial):
    for h in histories:
        dest = Path(f"results/exp49zzaf_{h}.npz")
        if dest.exists():
            continue
        data = []
        for key, trace in conditions(h,edges.center):
            _,_,_,seed,mode,_,layout,first,_ = key
            edges.trace = trace.copy()
            edges.log.clear()
            edges.whole.clear()
            _,d,scores = trial(seed,layout,first,observe_only=True)
            np.testing.assert_array_equal(trace,edges.trace)
            np.testing.assert_allclose(d[:,1:] @ edges.beta,scores,atol=1e-7,rtol=0)
            data.append(d)
            print(seed,mode,scores,flush=True)
        np.savez_compressed(dest,diag=data)


def summarize(df):
    assert len(df)==96 and df.seed.nunique()==32
    scores = df.pivot(index=["history","context","draw","sugar","negative"],columns="mode",values="margin")
    assert scores[["actual","retain"]].notna().all().all()
    ret = scores.xs(0,level="context")
    assert ret.notna().all().all()
    history = ret.groupby("history").mean()
    history["decay_effect"] = history.decay-history.hold
    history["update_effect"] = history.actual-history.decay
    history["retention_effect"] = history.retain-history.actual
    low = (history.decay_effect<0).groupby(history.index%2).sum()
    print(history.round(4).to_string())
    print("returns", (ret>0).sum().to_dict())
    print("decay harmful",low.min()>=3 and (ret.hold>0).sum()-(ret.decay>0).sum()>=2)
    print("history 3 reversals",((ret.loc[2].hold>0)&(ret.loc[2].decay<=0)).sum())
    counts = (scores[["actual","retain"]]>0).groupby(["context","sugar"]).sum()
    gain = counts.retain-counts.actual
    negative = scores.xs((1,1),level=("context","negative"))
    print(counts, "move negative", (negative[["actual","retain"]]>0).sum().to_dict())
    passed = (gain.loc[0].sum()>=2 and gain.min()>=0 and
              (negative.retain>0).sum()>=(negative.actual>0).sum() and
              (history.retention_effect>0).sum()>=6)
    print("advance",passed)
    return history,passed


def report():
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0).to_numpy()
    with np.load("docs/49zzw-replay.npz") as a:
        center = a["center"]
    keys,counts = [],[]
    for h in range(8):
        keys.extend(k for k,_ in conditions(h,center))
        with np.load(f"results/exp49zzaf_{h}.npz") as r:
            assert r["diag"].shape==(12,2,31)
            counts.extend(r["diag"])
    df = pd.DataFrame(keys,columns="history context draw seed mode sugar layout first negative".split())
    diag = np.stack(counts)
    scores = diag[:,:,1:] @ beta
    df["margin"] = (scores[:,0]-scores[:,1])*(1-2*(df["first"] ^ df.sugar))
    for _,g in df[df.negative==0].groupby("seed"):
        np.testing.assert_array_equal(diag[g.index[0]],diag[g.index[1]])
    history,_ = summarize(df)
    df.to_csv("docs/49zzaf-results.csv",index=False)
    history.to_csv("docs/49zzaf-history.csv")
    np.savez_compressed("docs/49zzaf-counts.npz",diag=diag)


if __name__=="__main__":
    report()
