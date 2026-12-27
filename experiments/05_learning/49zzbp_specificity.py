"""49zzbp and 49zzbq. Specificity and direct sensory convergence."""
from importlib import import_module

import sys
import numpy as np
import pandas as pd

cb = import_module("49zzaj_taste_check").ROOTS
bn = import_module("49zzbn_balanced")
types = ["LB3c","LB3d"]


def reliable(a):
    assert len(a)==8
    return a.sum()>=7 and min(a[0::2].sum(),a[1::2].sum())>=3


def main(repeat=False):
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    ids = np.searchsorted(roots,cb)
    with np.load("results/exp49j.npz") as g:
        assert not np.isin(ids,g["sources"]).any()
    assert ann.side.iloc[ids].tolist()==["left","right"]
    keep = np.isin(v,ids)
    u,v,w = u[keep],v[keep],w[keep]
    mapping = pd.read_csv("docs/49zzbn-panel.csv")
    cohort = "49zzam" if repeat else "49zzw"
    trials = pd.read_csv(f"docs/{cohort}-results.csv").query("offset==0")
    panels = {k:bn.subtype_roots(k) for k in types}
    if not repeat:
        panels.update({k:mapping[k].tolist() for k in ["reference","balanced"]})
    contacts,inputs,edges,pam = [],[],[],[]
    for name,panel in panels.items():
        selected = np.searchsorted(roots,panel)
        np.testing.assert_array_equal(roots[selected],panel)
        for target in ids:
            for pre in selected:
                link = w[(u==pre)&(v==target)]
                assert len(link)<=1
                edges.append([name,roots[target],ann.side.iloc[target],roots[pre],ann.side.iloc[pre],
                              ann.cell_type.iloc[pre],bool(len(link)),link.sum()])
        for h in range(8):
            rows = trials[trials.history==h]
            assert rows.initial.eq(h%2).all() and rows.arm.tolist()==["move","stay"]
            idx, = np.flatnonzero(rows.delivered)
            i = 0 if name in types else idx
            tag = {"reference":"ah","balanced":"bn"}.get(name,("bs_" if repeat else "bp_")+name)
            with np.load(f"results/exp49zz{tag}_{h}.npz") as r:
                x = r["whole"][i].astype(int)
                if name in types:
                    pi = r["indices"]
                    np.testing.assert_array_equal(roots[pi],r["roots"])
                    assert len(pi)==307 and len(r["mn9"])==1
                    contacts.append([name,h,x[selected].sum(),x[selected].min(),*x[ids],
                                     r["mn9"][i],r["early"][i,pi].sum(),x[pi].sum()])
                    pam.append(pd.DataFrame(dict(panel=name,history=h,root=roots[pi],
                                                 side=r["side"],cell=r["types"],spikes=x[pi])))
            for target in ids:
                mask = v==target
                pre = u[mask]
                drive = x[pre]*w[mask]
                direct = np.isin(pre,selected)
                pos = drive.clip(min=0)
                inputs.append([name,h,ann.side.iloc[target],x[selected].sum(),x[target],
                               drive[direct].sum(),drive[~direct].sum(),pos[direct].sum(),pos.sum(),
                               *[drive[direct&ann.cell_type.iloc[pre].eq(k).fillna(False).to_numpy(dtype=bool)].sum()
                                 for k in ["LB3b","LB3c","LB3d","LB4b"]]])
    c = pd.DataFrame(contacts,columns="panel history sensory minimum left right mn9 early late".split())
    c["cb"] = (c.left>0)&(c.right>0)
    c["detected"] = c.mn9>=30
    print(c.groupby("panel").mean().to_string())
    print(c.groupby("panel").minimum.min())
    a,b = (c[c.panel==k].set_index("history") for k in types)
    print("ratio",a.sensory.mean()/b.sensory.mean())
    for k in ["cb","detected"]:
        print(k,reliable(a[k].to_numpy()) and reliable(~b[k].to_numpy()))
    print("paired",a[["left","right","early","late"]]-b[["left","right","early","late"]])
    p = pd.concat(pam,ignore_index=True)
    by = p.pivot(index="root",columns=["panel","history"],values="spikes")
    delta = by["LB3c"]-by["LB3d"]
    for sign in [1,-1]:
        d = sign*delta
        print(sign,d[(d.mean(axis=1)>=1)&((d>0).sum(axis=1)>=7)])
    links = pd.DataFrame(edges,columns="panel target side source source_side cell present weight".split())
    data = pd.DataFrame(inputs,columns=("panel history side sensory spikes direct remaining positive_selected "
                                        "positive_total LB3b LB3c LB3d LB4b").split())
    data["majority"] = (data.positive_total>0)&(2*data.positive_selected>=data.positive_total)
    print(links.groupby(["panel","side"]).agg({"present":"sum","weight":"sum"}))
    print(data.groupby(["panel","side"]).mean().to_string())
    series = "bs" if repeat else "bp"
    direct = "bs" if repeat else "bq"
    c.to_csv(f"docs/49zz{series}-contacts.csv",index=False)
    p.to_csv(f"docs/49zz{series}-pam.csv",index=False)
    links.to_csv(f"docs/49zz{direct}-links.csv",index=False)
    data.to_csv(f"docs/49zz{direct}-inputs.csv",index=False)


if __name__=="__main__":
    main("--repeat" in sys.argv)
