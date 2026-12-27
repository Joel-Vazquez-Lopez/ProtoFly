"""49zzab. Reproduce the original DM1 reader errors and successes at the same seed."""
from pathlib import Path
import numpy as np
import pandas as pd


def simulate(block, edges, trial, roots):
    selection = pd.read_csv("docs/49zzr-results.csv")
    df = pd.read_csv("docs/49zzq-errors.csv",float_precision="round_trip")
    for idx in selection.row.to_list()[block::2]:
        path = Path(f"results/exp49zzab_{idx}.npz")
        if path.exists():
            continue
        r = df.loc[idx]
        with np.load(f"results/exp49zzp_{r.history}.npz") as data:
            trace = data["traces"][r.trial]
            kc = data["samples"][r.trial]
            diag = data["diagnostics"].reshape(-1,2,31)[r.trial]
        counts = []
        for on in (True,False):
            edges.trace = trace.copy() if on else np.zeros_like(trace)
            edges.log.clear()
            edges.whole.clear()
            x,d,scores = trial(int(r.seed),int(r.layout),int(r["first"]),observe_only=True)
            print("original",idx,on,scores,flush=True)
            if on:
                np.testing.assert_array_equal(x,kc)
                np.testing.assert_array_equal(d,diag)
                np.testing.assert_allclose(scores,[r.first_score,r.second_score],rtol=0,atol=1e-7)
                assert r["first"] ^ int(scores[1]>scores[0]) == r.chosen
            else:
                np.testing.assert_array_equal(edges.base,edges.actual)
            counts.append(np.stack(edges.whole))
        np.savez_compressed(path,whole=counts,roots=roots)


def report():
    selection = pd.read_csv("docs/49zzr-results.csv")
    df = pd.read_csv("docs/49zzq-errors.csv").loc[selection.row].reset_index(drop=True)
    assert df.sugar.eq(0).all()
    paths = pd.read_csv("docs/49zzx-routes.csv")
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0).to_numpy()
    nodes = np.unique(np.r_[model.root,paths.root])
    observations = []
    for i in selection.row:
        with np.load(f"results/exp49zzab_{i}.npz") as data:
            ix = np.searchsorted(data["roots"],nodes)
            np.testing.assert_array_equal(data["roots"][ix],nodes)
            observations.append(data["whole"][:,:,ix])
    obs = np.stack(observations)
    np.savez_compressed("docs/49zzab-counts.npz",roots=nodes,counts=obs)
    aligned = np.stack([pair[:,[first,1-first]] for pair,first in zip(obs,df["first"])])
    delta = aligned[:,0]-aligned[:,1]
    mbon = aligned[:,:,:,np.searchsorted(nodes,model.root)]
    contrib = (mbon[:,:,0]-mbon[:,:,1])*beta
    on,off = (contrib.sum(axis=2)).T
    np.testing.assert_allclose(on,df.spike,atol=1e-7,rtol=0)
    out = selection["row history episode category".split()].copy()
    out["on"],out["off"],out["shift"] = on,off,on-off
    out["mechanism"] = np.select([on>0,off>0,on>off],["success","harmful","insufficient"],default="no improvement")
    out.to_csv("docs/49zzab-results.csv",index=False)
    print(out.round(4).to_string(index=False))
    rows, stages = [], []
    for group in ("reader","correct"):
        m = selection.category.to_numpy()==group
        assert m.sum() == 5
        for j,r in enumerate(model.itertuples()):
            change = delta[m,:,np.searchsorted(nodes,r.root)]
            portion = contrib[m,0,j]
            rows.append([group,r.root,r.cell_type,r.side,beta[j],change[:,0].mean(),change[:,1].mean(),
                         portion.mean(),contrib[m,1,j].mean(),(portion<0).sum(),(on[m]-portion>0).sum()])
        for name,path in paths.groupby("route",sort=False):
            failed = False
            for r in path.itertuples():
                raw = delta[m,:,np.searchsorted(nodes,r.root)]
                signed = raw[:,0]*r.expected
                reliable = (signed>0).sum()>=4 and signed.mean()>=1
                stages.append([group,name,r.step,r.root,r.type,r.side,r.expected,*raw.mean(0),
                               (signed>0).sum(),reliable,not reliable and not failed])
                failed |= not reliable
    cells = pd.DataFrame(rows,columns="group root cell side beta dm1 dm4 on_mean off_mean negative without".split())
    cells.to_csv("docs/49zzab-cells.csv",index=False)
    stages = pd.DataFrame(stages,columns="group route step root cell side expected dm1 dm4 wins reliable first".split())
    stages.to_csv("docs/49zzab-stages.csv",index=False)
    print(cells[cells.beta!=0].sort_values(["group","on_mean"]).round(4).to_string(index=False))
    print(stages[stages["first"]].groupby(["group","step"]).size())
    print(stages[stages.cell.isin(["DNa02","DNg100"])].drop_duplicates(["group","root"])[
        "group cell side dm1 dm4".split()].to_string(index=False))


if __name__ == "__main__":
    report()
