"""49zzcb. Compare memory orientation, observed projection and KC drive."""
from importlib import import_module

import numpy as np
import pandas as pd


def weights():
    with np.load("results/exp49zy.npz") as a:
        ids = a["ids"]
    with np.load("results/exp49j.npz") as a:
        roots,u,v,w = (a[k] for k in ["roots","pre","post","signed"])
        targets = a["sources"]
    cells = pd.read_csv("docs/49zzg-cells.csv")
    np.testing.assert_array_equal(roots[targets],cells.root)
    keep = np.isin(roots[u],ids)&np.isin(v,targets)
    assert keep.sum()==15535 and (w[keep]>0).all()
    matrix = np.zeros((len(ids),len(targets)))
    np.testing.assert_array_equal(roots[np.searchsorted(roots,ids)],ids)
    np.add.at(matrix,(pd.Index(ids).get_indexer(roots[u[keep]]),
                      pd.Index(targets).get_indexer(v[keep])),w[keep])
    np.testing.assert_array_equal(matrix.sum(1),np.load("results/exp49zz_weights.npy"))
    return matrix


def main():
    d = pd.read_csv("docs/49zzbz-results.csv")
    template = import_module("49zzca_identity").contrast()
    with np.load("docs/49zzbw-replay.npz") as r:
        traces,center = r["traces"][d.trial],r["center"]
        orig,slots = r["obs"][d.trial],r["diag"][d.trial,:,0].astype(int)
        final = r["final"][d.trial]
    with np.load("docs/49zzbz-replay.npz") as r:
        probe,second = r["obs"],r["diag"][:,:,0].astype(int)
        np.testing.assert_array_equal(d.trial,r["idx"])
    rules = import_module("49zw_omissions")
    for i,row in enumerate(d.itertuples()):
        e = rules.eligibility(orig[i]-center[slots[i]],row.chosen^row.first)
        np.testing.assert_array_equal(final[i],rules.update(traces[i],e,30*int(row.detected)))
    matrix = weights()
    total = matrix.sum(1)
    scale = import_module("49zz_drive").scale(4*traces)
    bank = []
    for mode,x,side in [("original",orig,slots),("symmetric",probe,second)]:
        centered = x-center[side]
        diff = centered[:,0]-centered[:,1]
        sign = 1-2*d.target_order.to_numpy()
        orientation = (traces@template)*(1-2*d.sugar.to_numpy())
        projected = (diff*traces).sum(1)*sign/np.maximum(np.linalg.norm(diff,axis=1),1)
        drive = x*total
        assert (drive.sum(2)>0).all()
        loss = 1-(drive*scale[:,None,:]).sum(2)/drive.sum(2)
        margin = (loss[:,0]-loss[:,1])*sign
        correct = d.correct if mode=="original" else d.probe
        stage = np.select([orientation<=0,projected<=0,margin<=0],
                          ["orientation","projection","efficacy"],default="positive")
        out = pd.DataFrame(dict(mode=mode,trial=d.trial,affected=d.affected,correct=correct,
                                orientation=orientation,projection=projected,efficacy=margin,stage=stage))
        bank.append(out)
        print(mode,pd.crosstab(out.stage,[out.correct,out.affected]))
        print(out[~out.correct].to_string(index=False))
    pd.concat(bank).to_csv("docs/49zzcb-stages.csv",index=False)
    np.savez_compressed("docs/49zzcb-weights.npz",matrix=matrix)


if __name__=="__main__":
    main()
