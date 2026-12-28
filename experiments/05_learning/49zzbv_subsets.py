"""49zzbv. Disjoint bilateral subsets of the original subtype stimuli."""
from importlib import import_module

import numpy as np
import pandas as pd

bp = import_module("49zzbp_specificity")
upstream = import_module("49zzbu_pair").sources


def evaluate(d):
    assert len(d)==16 and d.minimum.min()>0
    assert (d.part==(d.history//2)%2).all()
    for part in [0,1]:
        g = d[d.part==part]
        x = g.groupby("panel").sensory.mean()
        print(part,"ratio",x.LB3c/x.LB3d)
        assert .9<=x.LB3c/x.LB3d<=1.1
    print(d.groupby(["panel","part"]).mean().T)
    for name in ["cb","mn9_hit","up"]:
        a,b = (d[d.panel==typ].sort_values("history")[name].to_numpy() for typ in bp.types)
        print(name,a.sum(),b.sum(),bp.reliable(a) and bp.reliable(~b))


def main():
    with np.load("results/exp49j.npz") as g:
        roots = g["roots"]
    ids = np.searchsorted(roots,upstream+bp.cb)
    rows,stimuli = [],[]
    for typ in bp.types:
        selected = np.array(bp.bn.subtype_roots(typ))
        for h in range(8):
            part = (h//2)%2
            with np.load(f"results/exp49zzbv_{typ}_{h}.npz") as r:
                x = r["whole"][0]
                panel = np.searchsorted(roots,selected[part::2])
                off = np.searchsorted(roots,selected[1-part::2])
                for i,k in enumerate(panel):
                    stimuli.append([typ,h,part,i,roots[k],x[k]])
                rows.append([typ,h,part,x[panel].sum(),x[panel].min(),x[off].sum(),
                             *x[ids],r["mn9"][0],x[r["indices"]].sum()])
    d = pd.DataFrame(rows,columns=("panel history part sensory minimum inactive upstream_left upstream_right "
                                   "left right mn9 pam").split())
    d["cb"] = (d.left>0)&(d.right>0)
    d["mn9_hit"] = d.mn9>=30
    d["up"] = (d.upstream_left>0)&(d.upstream_right>0)
    d.to_csv("docs/49zzbv-contacts.csv",index=False)
    pd.DataFrame(stimuli,columns="panel history part stream root spikes".split()).to_csv("docs/49zzbv-inputs.csv",index=False)
    evaluate(d)


if __name__=="__main__":
    main()
