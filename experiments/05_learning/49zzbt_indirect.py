"""49zzbt. Indirect sensory drive into left and right CB0573."""
from importlib import import_module
import sys
import numpy as np
import pandas as pd

bp = import_module("49zzbp_specificity")


def main(repeat):
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    ids = np.searchsorted(roots,bp.cb)
    panels = [np.searchsorted(roots,bp.bn.subtype_roots(t)) for t in bp.types]
    all_stim = np.union1d(*panels)
    series = "bs" if repeat else "bp"
    obs = []
    for typ in bp.types:
        spikes = []
        for h in range(8):
            with np.load(f"results/exp49zz{series}_{typ}_{h}.npz") as r:
                spikes.append(r["whole"][0])
        obs.append(np.stack(spikes).astype(int))
    data = pd.read_csv("docs/49zzbs-inputs.csv" if repeat else "docs/49zzbq-inputs.csv")
    rows = []
    for target in ids:
        side = ann.side.iloc[target]
        mask = (v==target)&(w!=0)
        pre,weights = u[mask],w[mask]
        indirect = ~np.isin(pre,all_stim)
        assert len(set(pre))==len(pre)
        for typ,panel,x in zip(bp.types,panels,obs):
            d = data[(data.panel==typ)&(data.side==side)].sort_values("history")
            other = (~indirect)&~np.isin(pre,panel)
            cross = x[:,pre[other]]@weights[other]
            np.testing.assert_array_equal(x[:,pre[indirect]]@weights[indirect]+cross,d.remaining)
            print(side,typ,"other panel",cross.mean())
        delta = obs[0][:,pre]-obs[1][:,pre]
        gains = delta.mean(0)*weights
        denom = gains[indirect&(weights>0)].clip(min=0).sum()
        for i in np.flatnonzero(indirect&(weights>0)):
            k = pre[i]
            a = delta[:,i]
            incoming = (v==k)&(w>0)
            contacts = [w[incoming&np.isin(u,p)].sum() for p in panels]
            rows.append([side,roots[k],ann.cell_type.iloc[k],ann.side.iloc[k],k in ids,
                         weights[i],*contacts,*a,gains[i],max(0,gains[i])/denom if denom else 0,
                         a.mean()>=1 and bp.reliable(a>0),a.mean()<=-1 and bp.reliable(a<0)])
    out = pd.DataFrame(rows,columns=("side source cell origin cb weight LB3c LB3d d0 d1 d2 d3 d4 d5 d6 d7 "
                                     "gain share passes reverse").split())
    out = out.sort_values(["side","gain","source"],ascending=[True,False,True])
    if repeat:
        locked = pd.read_csv("docs/49zzbt-bp.csv").query("passes").drop_duplicates("side")
        print(out.merge(locked[["side","source"]],on=["side","source"]).to_string(index=False))
    print(out.groupby("side")[["passes","reverse"]].sum())
    print(out.groupby("side").head(3).to_string(index=False))
    out.to_csv(f"docs/49zzbt-{series}.csv",index=False)


if __name__=="__main__":
    main("--repeat" in sys.argv)
