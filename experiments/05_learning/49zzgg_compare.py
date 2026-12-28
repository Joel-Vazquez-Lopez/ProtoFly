"""Paired changes after restricting the learned multiplier."""
from importlib import import_module

import numpy as np
import pandas as pd

co = import_module("49zzco_fresh")


def data(tag):
    d = pd.read_csv(f"docs/49zz{tag}-results.csv",float_precision="round_trip")
    p = pd.read_csv(f"docs/49zz{tag}-paths.csv",float_precision="round_trip")
    with np.load(f"docs/49zz{tag}-replay.npz") as f:
        return d,p,dict(f)


def compare(tag="gg",baseline="cs",independent=False):
    b,p0,x = data(baseline)
    d,p,a = data(tag)
    triples,gates,matched = co.audit(d,p,a,two=True,independent=independent)
    pd.testing.assert_frame_equal(b[co.expanded(True,independent).columns],d[co.expanded(True,independent).columns])
    first = d.index[d.episode==1]
    pd.testing.assert_frame_equal(d.loc[first],b.loc[first])
    pd.testing.assert_frame_equal(p[p.trial.isin(first)].reset_index(drop=True),
                                  p0[p0.trial.isin(first)].reset_index(drop=True))
    for k in x:
        np.testing.assert_array_equal(x[k][first],a[k][first])
    z = d[["history","episode","arm","offset","initial","sugar"]].copy()
    z["choice_change"] = b.chosen!=d.chosen
    z["contact_change"] = b.contact!=d.contact
    z["taste_error"] = ~d.taste_ok
    z["miss"] = ~d.correct
    z["kc_changed"] = (x["obs"]!=a["obs"]).any(1).sum(1)
    z["mbon_changed"] = (x["diag"][:,:,1:]!=a["diag"][:,:,1:]).any(1).sum(1)
    beta = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip").beta.to_numpy()
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    for name,q,r in [("base",b,x),("restricted",d,a)]:
        kc = sum(r["obs"][:,:,sides==side].sum(2)*beta[30+j] for j,side in enumerate(["left","right"]))
        mb = r["diag"][:,:,1:]@beta[:30]
        np.testing.assert_allclose(mb+kc,q[["first_score","second_score"]],atol=1e-7,rtol=0)
        z[name+"_kc"] = kc[:,1]-kc[:,0]
        z[name+"_mbon"] = mb[:,1]-mb[:,0]
        z[name+"_margin"] = q.second_score-q.first_score
    late = triples[triples.offset>=2].joint.sum()
    gates["retention"] = all(gates.values()) and late>=15 and d.loc[d.episode.between(2,4),"correct"].sum()>=23
    return z,triples,gates


if __name__=="__main__":
    z,t,g = compare()
    print(g)
    print(z[["choice_change","contact_change","taste_error","miss"]].sum())
    for key in ["kc_changed","mbon_changed","choice_change","contact_change","taste_error"]:
        print(key,z[z[key]>0].head(1).to_string(index=False))
    z.to_csv("docs/49zzgg-comparison.csv",index=False)
