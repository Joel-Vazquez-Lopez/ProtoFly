"""49zzao. Same-seed opposite-layout neural probes."""
from pathlib import Path
import numpy as np
import pandas as pd


def records():
    df = pd.read_csv("docs/49zzam-results.csv",float_precision="round_trip")
    return df[df.episode.between(2,6)].copy()


def simulate(histories,edges,trial):
    df = records()
    with np.load("docs/49zzam-replay.npz") as a:
        traces = a["traces"]
    for h in histories:
        dest = Path(f"results/exp49zzao_{h}.npz")
        if dest.exists():
            continue
        data = []
        for r in df[df.history==h].itertuples():
            edges.trace = traces[r.Index].copy()
            edges.log.clear()
            edges.whole.clear()
            _,d,s = trial(r.seed,1-r.layout,r.first,observe_only=True)
            np.testing.assert_array_equal(edges.trace,traces[r.Index])
            np.testing.assert_allclose(d[:,1:] @ edges.beta,s,rtol=0,atol=1e-7)
            data.append(d)
            print(h,r.episode,s,flush=True)
        np.savez_compressed(dest,diag=data)


def compare(df,swapped):
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0).to_numpy()
    with np.load("docs/49zzam-replay.npz") as a:
        orig = a["mbon"][df.index]
    np.testing.assert_allclose(orig @ beta,df[["first_score","second_score"]],atol=1e-7,rtol=0)
    orientation = (1-2*df.target_order.to_numpy())[:,None]
    def terms(x):
        return (x[:,0].astype(float)-x[:,1])*beta*orientation
    a,b = terms(orig),terms(swapped)
    np.testing.assert_allclose(a.sum(1),df.margin,rtol=0,atol=1e-7)
    out = df["history episode seed sugar target_order target_side margin".split()].copy()
    out["swapped"] = b.sum(1)
    left = out.target_side.eq(0)
    out["left"] = out.margin.where(left,out.swapped)
    out["right"] = out.swapped.where(left,out.margin)
    out["delta"] = out.left-out.right
    contribution = (a-b)*(1-2*df.target_side.to_numpy())[:,None]
    np.testing.assert_allclose(contribution.sum(1),out.delta,atol=1e-7,rtol=0)
    return out,pd.DataFrame(contribution,index=df.index,columns=model.root.astype(str))


def report():
    df = records()
    diag = []
    for h in range(8):
        with np.load(f"results/exp49zzao_{h}.npz") as r:
            diag.extend(r["diag"])
    diag = np.stack(diag)
    assert diag.shape==(40,2,31)
    out,c = compare(df,diag[:,:,1:])
    for odor,g in out.groupby("sugar"):
        wins = (g[["left","right"]]>0)
        histories = g.groupby("history").delta.mean()
        right = g[g.target_side==1]
        print(odor,wins.sum().to_dict(),wins.groupby(g.target_order).sum(),histories.to_dict(),
              "mean",g.delta.mean(),"positive",(g.delta>0).sum(),
              "rescued",((right.margin<0)&(right.swapped>0)).sum(),
              "lost",((g.margin>0)&(g.swapped<=0)).sum())
        print(c.loc[g.index,["720575940628783363","720575940623381956","720575940617552340"]].mean())
    d,e = [out[out.sugar==k] for k in (0,1)]
    def gap(g):
        return (g.left>0).sum()-(g.right>0).sum()
    passed = gap(d)>=4 and (d.delta>0).sum()>=14 and (d.groupby("history").delta.mean()>0).sum()>=3
    print("side effect",passed,"specific",passed and abs(gap(e))<=2 and abs(e.delta.mean())<abs(d.delta.mean()))
    out.to_csv("docs/49zzao-results.csv",index_label="row")
    c.to_csv("docs/49zzao-contributions.csv",index_label="row")
    np.savez_compressed("docs/49zzao-counts.npz",diag=diag)


if __name__=="__main__":
    report()
