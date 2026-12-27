"""49zzat. Swap layout on eight retained-policy returns only."""
from pathlib import Path
import numpy as np
import pandas as pd


def records():
    df = pd.read_csv("docs/49zzap-results.csv",float_precision="round_trip")
    df = df[(df.episode==6)&(df.policy==0)]
    assert df.history.tolist()==list(range(8))
    return df


def simulate(edges,trial):
    with np.load("docs/49zzap-replay.npz") as a:
        traces = a["traces"]
    for row in records().itertuples():
        dest = Path(f"results/exp49zzat_{row.history}.npz")
        if dest.exists():
            continue
        edges.trace = traces[row.Index].copy()
        edges.log.clear()
        edges.whole.clear()
        _,diag,s = trial(row.seed,1-row.layout,row.first,observe_only=True)
        np.testing.assert_array_equal(edges.trace,traces[row.Index])
        np.testing.assert_allclose(diag[:,1:] @ edges.beta,s,rtol=0,atol=1e-7)
        np.savez_compressed(dest,diag=diag)
        print(row.history,s,flush=True)


def compare(original,swapped):
    df = records()
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0).to_numpy()
    np.testing.assert_allclose(original @ beta,df[["first_score","second_score"]],atol=1e-7,rtol=0)
    def terms(x):
        return (x[:,0].astype(float)-x[:,1])*beta*(1-2*df.target_order.to_numpy()[:,None])
    a,b = terms(original),terms(swapped)
    effect = (a-b)*(1-2*df.target_side.to_numpy()[:,None])
    out = df[["history","sugar","target_side","target_order"]].copy()
    out["before"],out["after"] = a.sum(1),b.sum(1)
    out["left_advantage"] = effect.sum(1)
    np.testing.assert_allclose(out.left_advantage,(out.before-out.after)*(1-2*out.target_side),atol=1e-7)
    for j in np.flatnonzero((model.side=="right")&(model.cell_type=="MBON09")):
        out[str(model.root.iloc[j])] = effect[:,j]
    return out


if __name__=="__main__":
    df = records()
    with np.load("docs/49zzap-replay.npz") as a:
        original = a["diag"][df.index,:,1:]
    swapped = np.stack([np.load(f"results/exp49zzat_{h}.npz")["diag"][:,1:] for h in range(8)])
    out = compare(original,swapped)
    print(out.round(4).to_string(index=False))
    print(out.groupby("sugar").left_advantage.agg(["mean",lambda x:(x>0).sum()]))
    out.to_csv("docs/49zzat-results.csv",index_label="row")
    np.savez_compressed("docs/49zzat-counts.npz",swapped=swapped)
