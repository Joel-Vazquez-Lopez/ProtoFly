"""49zzcc. Separate fractional and absolute drive by target side."""
from importlib import import_module

import numpy as np
import pandas as pd


def margins(ref,remaining,spikes,sign):
    valid = (ref>0).all(axis=1)
    loss = 1-np.divide(remaining,ref,out=np.full_like(ref,np.nan),where=ref>0)
    fraction = (loss[:,0]-loss[:,1])*sign
    drive = (remaining[:,1]-remaining[:,0])*sign
    spike = (spikes[:,1]-spikes[:,0])*sign
    return valid,fraction,drive,spike


def main():
    with np.load("docs/49zzcb-weights.npz") as r:
        weights = r["matrix"]
    nodes = pd.read_csv("docs/49zzg-cells.csv")
    d = pd.read_csv("docs/49zzbz-results.csv")
    prior = pd.read_csv("docs/49zzcb-stages.csv")
    with np.load("docs/49zzbw-replay.npz") as r:
        traces = r["traces"][d.trial]
        orig = r["obs"][d.trial],r["diag"][d.trial,:,1:].astype(float)
    with np.load("docs/49zzbz-replay.npz") as r:
        sym = r["obs"],r["diag"][:,:,1:].astype(float)
    sign = 1-2*d.target_order.to_numpy()
    factors = import_module("49zz_drive").scale(4*traces)
    rows,cells = [],[]
    for name,(x,spikes) in [("original",orig),("symmetric",sym)]:
        g = prior[prior["mode"]==name].reset_index(drop=True)
        np.testing.assert_array_equal(g.trial,d.trial)
        selected = (~g.affected)&(~g.correct)&(g.stage=="positive")
        ref = x@weights
        actual = (x*factors[:,None,:])@weights
        totals = []
        for side in ["left","right"]:
            mask = nodes.side.to_numpy()==side
            a,b,c = [arr[:,:,mask].sum(axis=2) for arr in (ref,actual,spikes)]
            totals.append((a,b,c))
            valid,f,drive,z = margins(a,b,c,sign)
            assert valid.all()
            stage = np.select([f<=0,drive<=0,z<=0],["fraction","absolute","spikes"],default="all_positive")
            print(name,side,pd.crosstab(stage,[selected,g.correct]))
            rows.append(pd.DataFrame(dict(mode=name,side=side,trial=d.trial,selected=selected,
                    correct=g.correct,fraction=f,drive=drive,spikes=z,stage=stage)))
        a,b,c = np.sum(totals,axis=0)
        np.testing.assert_allclose(a,x@weights.sum(1))
        np.testing.assert_allclose(b,(x*factors[:,None,:])@weights.sum(1))
        np.testing.assert_allclose(margins(a,b,c,sign)[1],g.efficacy,atol=1e-10)
        ok,f,drive,z = margins(ref,actual,spikes,sign[:,None])
        for j,node in enumerate(nodes.itertuples()):
            idx = selected.to_numpy()&ok[:,j]
            cells.append([name,node.root,node.side,node.cell_type,selected.sum(),idx.sum(),
                          (f[idx,j]>0).sum(),(drive[idx,j]>0).sum(),(z[idx,j]>0).sum(),
                          ((f[idx,j]>0)&(drive[idx,j]>0)&(z[idx,j]>0)).sum()])
    out = pd.DataFrame(cells,columns="mode root side cell errors valid fraction drive spikes joint".split())
    print(out[out.side=="right"].groupby("root").joint.sum().sort_values().tail())
    pd.concat(rows).to_csv("docs/49zzcc-pooled.csv",index=False)
    out.to_csv("docs/49zzcc-cells.csv",index=False)


if __name__=="__main__":
    main()
