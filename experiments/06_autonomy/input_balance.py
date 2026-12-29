"""A05. Exact two-factor decomposition at fixed emitted counts."""
import pandas as pd
import numpy as np
from steering_inputs import IDS, NAMES

TERMS = ["wiring","firing","unresolved"]


def audit(e):
    details = []
    for name in NAMES[1:]:
        with np.load(f"docs/phase2-{name}.npz") as f:
            d = e.assign(mass=e.syn_count*f["counts"][e.pre_index])
        g = d.groupby(["cell_type","sign","post_root_id"])[["syn_count","mass"]].sum().unstack(fill_value=0)
        wl,wr = (g["syn_count"][i] for i in IDS)
        ml,mr = (g["mass"][i] for i in IDS)
        fl,fr = ml/wl,mr/wr
        s = g.index.get_level_values("sign").to_numpy()
        paired = (wl>0)&(wr>0)&(g.index.get_level_values("cell_type")!="untyped")
        gap = s*(ml-mr)
        rows = pd.DataFrame(dict(history=name,left_w=wl,right_w=wr,left_f=fl,right_f=fr,
                                 gap=gap,wiring=(s*(wl-wr)*(fl+fr)/2).where(paired,0),
                                 firing=(s*(fl-fr)*(wl+wr)/2).where(paired,0),
                                 unresolved=gap.where(~paired,0)))
        details.append(rows.reset_index())
    a = pd.concat(details,ignore_index=True)
    np.testing.assert_allclose(a[TERMS].sum(axis=1),a.gap,atol=1e-6,rtol=0)
    t = a.groupby("history",sort=False)[["gap",*TERMS]].sum()
    np.testing.assert_allclose(t[TERMS].sum(axis=1),t.gap,atol=1e-6,rtol=0)
    w = t.loc[["withdraw","repeat"]]
    hits = [k for k in TERMS if (w.gap>0).all() and (w[k]>=.6*w.gap).all()
            and (w[k]>w[TERMS].drop(columns=k).abs().max(axis=1)).all() and t.loc["on",k]>0]
    return a,t.reset_index(),hits


if __name__=="__main__":
    a,t,hits = audit(pd.read_csv("docs/phase2-a04-inputs.csv"))
    a.to_csv("docs/phase2-a05-types.csv",index=False)
    t.to_csv("docs/phase2-a05-summary.csv",index=False)
    print(t.to_string(index=False),hits)
    print(a[a.history=="withdraw"].nlargest(7,"gap").to_string(index=False))
