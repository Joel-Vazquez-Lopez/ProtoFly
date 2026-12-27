"""49zzae. Factor the history effect into hold, decay and signed update."""
from pathlib import Path
import numpy as np
import pandas as pd

MODES = ["zero","hold","decay","actual"]


def states(r, center):
    a,b = r["records"][4:6]
    assert a[0]==5 and b[0]==6 and a[6]==a[5]==a[4] and 0<=a[7]<30
    side = r["diagnostics"][8:10,0].astype(int)
    z = r["samples"][4]-center[side]
    idx = int(a[3]) ^ int(a[5])
    v = z[idx]-z[1-idx]
    hold = r["traces"][4]
    decay = .6*hold
    np.testing.assert_array_equal(decay-v/max(np.linalg.norm(v),1.),r["traces"][5])
    return hold,decay


def simulate(histories, edges, trial):
    for h in histories:
        dest = Path(f"results/exp49zzae_{h}.npz")
        if dest.exists():
            continue
        with np.load(f"results/exp49zzw_{h}.npz") as r:
            variants = states(r,edges.center)
            seed,layout,first = r["records"][5,1:4].astype(int)
        activity = []
        for v in variants:
            edges.log.clear()
            edges.whole.clear()
            edges.trace = v.copy()
            _,d,scores = trial(int(seed),int(layout),int(first),observe_only=True)
            np.testing.assert_array_equal(v,edges.trace)
            activity.append(d)
            print(h,scores,flush=True)
        np.savez_compressed(dest,diag=activity)


def report():
    df = pd.read_csv("docs/49zzz-returns.csv",float_precision="round_trip")
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0).to_numpy()
    returns = pd.read_csv("docs/49zzw-results.csv").query("episode == 6")
    np.testing.assert_array_equal(returns.history,df.history)
    with np.load("docs/49zzw-replay.npz") as data:
        actual = data["mbon"][returns.index]
    with np.load("docs/49zzz-reset.npz") as data:
        zero = data["mbon"]
    probes = []
    for h in df.history:
        with np.load(f"results/exp49zzae_{h}.npz") as data:
            probes.append(data["diag"][:,:,1:])
    activity = np.stack(probes)
    x = np.concatenate([zero[:,None],activity,actual[:,None]],axis=1)
    ordered = np.stack([v[:,[slot,1-slot]] for v,slot in zip(x,df.target_order)])
    diff = ordered[:,:,0]-ordered[:,:,1]
    margins = diff @ beta
    np.testing.assert_allclose(margins[:,[0,3]],df[["off","margin"]],atol=1e-7,rtol=0)
    out = df["history sugar layout first".split()].copy()
    out[MODES] = margins
    changes = ["prior","decay_effect","update"]
    out[changes] = np.diff(margins,axis=1)
    np.testing.assert_allclose(out[changes].sum(axis=1),df["shift"],rtol=0,atol=1e-7)
    out.to_csv("docs/49zzae-returns.csv",index=False)
    np.savez_compressed("docs/49zzae-counts.npz",ordered=ordered.astype(np.int32))
    print(out.round(4).to_string(index=False))
    reduced = (out["update"]<0).groupby(out.sugar).sum()
    print("decreased",reduced.to_list(),"wins", (out[MODES]>0).sum().to_dict(),
          "broadly adverse",reduced.min()>=3 and (out.decay>0).sum()-(out.actual>0).sum()>=2)
    for j in np.flatnonzero((model.side=="right") & model.cell_type.isin(["MBON07","MBON02"])):
        print(model.root[j], "target / alternative update effect",
              (ordered[:,3,:,j]-ordered[:,2,:,j]).mean(0),"history 3",ordered[2,3,:,j]-ordered[2,2,:,j])


if __name__ == "__main__":
    report()
