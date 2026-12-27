"""49zzz. Matched removal of stored history before the first post-omission choice."""
from pathlib import Path

import numpy as np
import pandas as pd


def simulate(histories, edges, trial, roots):
    for h in histories:
        path = Path(f"results/exp49zzz_{h}.npz")
        if path.exists():
            continue
        with np.load(f"results/exp49zzw_{h}.npz") as r:
            np.testing.assert_array_equal(roots,r["roots"])
            rec = r["records"][5]
            assert rec[0] == 6
            seed,layout,first = rec[1:4].astype(int)
            original = r["traces"][5]
            whole = r["whole"][10:12]
            samples,diag = r["samples"][5],r["diagnostics"][10:12]
        for on in (True,False):
            edges.trace = original.copy() if on else np.zeros_like(original)
            edges.log.clear()
            edges.whole.clear()
            x,d,scores = trial(int(seed),int(layout),int(first),observe_only=True)
            print(h,on,scores,flush=True)
            if on:
                np.testing.assert_array_equal(whole,edges.whole)
                np.testing.assert_array_equal(samples,x)
                np.testing.assert_array_equal(diag,d)
                np.testing.assert_allclose(scores,rec[-2:],rtol=0,atol=1e-7)
                assert first ^ int(scores[1]>scores[0]) == rec[5]
            else:
                np.testing.assert_array_equal(edges.base,edges.actual)
                np.savez_compressed(path,whole=edges.whole,diag=d,scores=scores)


def report():
    df = pd.read_csv("docs/49zzw-results.csv",float_precision="round_trip")
    returns = df[df.episode==6].copy()
    assert returns.history.tolist() == list(range(8))
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0).to_numpy()
    routes = pd.read_csv("docs/49zzx-routes.csv")
    nodes = routes.drop_duplicates("index").sort_values("index")
    with np.load("docs/49zzw-replay.npz") as data:
        on = data["mbon"][returns.index].astype(float)
        native = data["neurons"][returns.index].astype(float)
        np.testing.assert_array_equal(nodes.root,data["roots"])
    off, reset = [], []
    for h in range(8):
        with np.load(f"results/exp49zzz_{h}.npz") as r:
            np.testing.assert_allclose(r["diag"][:,1:] @ beta,r["scores"],atol=1e-7,rtol=0)
            off.append(r["diag"][:,1:])
            reset.append(r["whole"][:,nodes["index"]])
    off = np.asarray(off,dtype=float)
    reset = np.asarray(reset,dtype=float)
    t = returns.target_order.to_numpy()
    ix = np.arange(8)
    def contrast(x):
        return x[ix,t]-x[ix,1-t]
    returns["off"] = contrast(off) @ beta
    returns["shift"] = returns.margin-returns.off
    returns["off_selected"] = returns["first"] ^ ((off @ beta)[:,1] > (off @ beta)[:,0]).astype(int)
    returns["off_correct"] = returns.off_selected == returns.sugar
    delta = on-off
    effect = contrast(delta)*beta
    np.testing.assert_allclose(effect.sum(axis=1),returns["shift"],rtol=0,atol=1e-7)
    returns.to_csv("docs/49zzz-returns.csv",index=False)
    np.savez_compressed("docs/49zzz-reset.npz",mbon=off.astype(np.int32),neurons=reset.astype(np.int32),
                        contributions=effect)
    summary = []
    cells = []
    for o in (0,1):
        mask = returns.sugar.to_numpy()==o
        values = (native-reset)[ix,t][mask]
        for r in routes.itertuples():
            j = nodes.root.to_list().index(r.root)
            raw = values[:,j]
            signed = raw*r.expected
            wins = (signed>0).sum()
            summary.append([o,r.route,r.step,r.root,r.type,r.side,raw.mean(),signed.mean(),wins,
                            wins>=3 and signed.mean()>=1])
        for j,r in enumerate(model.itertuples()):
            change = delta[ix,t,j][mask]
            cells.append([o,r.root,r.cell_type,r.side,change.mean(),delta[ix,1-t,j][mask].mean(),
                          effect[mask,j].mean()])
    pd.DataFrame(summary,columns="odor route step root cell side raw signed wins reliable".split()).to_csv(
        "docs/49zzz-paths.csv",index=False)
    table = pd.DataFrame(cells,columns="odor root cell side target_change other_change contribution".split())
    table.to_csv("docs/49zzz-cells.csv",index=False)
    print(returns["history sugar layout first off margin shift off_correct correct".split()].round(4).to_string(index=False))
    print(table[(table.side=="right") & (table.cell.isin(["MBON07","MBON02"]))].round(4).to_string(index=False))
    positive = (returns["shift"]>0).groupby(returns.sugar).sum()
    gain = (returns.chosen==returns.sugar).sum()-returns.off_correct.sum()
    print("positive",positive.tolist(),"gain",gain,"pass",positive.min()>=3 and gain>=2)


if __name__ == "__main__":
    report()
