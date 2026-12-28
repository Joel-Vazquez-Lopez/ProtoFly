"""Independent 12-target cohort and preregistered MBON07 score diagnostic."""
from importlib import import_module

import numpy as np
import pandas as pd

paired = import_module("49zzgg_compare")
co = paired.co
ROOT = 720575940628783363


def diagnostic(d,a):
    model = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip")
    j = model.feature.tolist().index(str(ROOT))
    assert j<30 and pd.read_csv("docs/49zzgi-ranks.csv").feature.iloc[0]==ROOT
    beta = model.beta.to_numpy()
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    x = np.concatenate([a["diag"][:,:,1:]]+[a["obs"][:,:,sides==k].sum(2,keepdims=True)
                                              for k in ["left","right"]],axis=2)
    scores = x@beta
    np.testing.assert_allclose(scores,d[["first_score","second_score"]],atol=1e-7,rtol=0)
    direction = np.where(d["first"]==d.sugar,-1,1)
    z = d[["history","initial","episode","arm","offset","chosen","sugar","correct"]].copy()
    z["leader"] = (x[:,1,j].astype(float)-x[:,0,j])*beta[j]*direction
    z["margin"] = (scores[:,1]-scores[:,0])*direction
    np.testing.assert_array_equal(z.margin>0,d.chosen==d.sugar)
    reduced = beta.copy()
    reduced[j] = 0
    alt = x@reduced
    z["without"] = (alt[:,1]-alt[:,0])*direction
    np.testing.assert_allclose(z.without,z.margin-z.leader,atol=1e-12,rtol=0)
    z["without_ok"] = (d["first"]^alt.argmax(1))==d.sugar
    second = z[z.episode==2]
    assert len(second)==8
    late = z[z.offset>=2]
    def triples(col):
        return late.groupby(["initial","history","offset"])[col].all().sum()
    gate = (second.leader>0).groupby(second.initial).sum()
    full,drop = triples("correct"),triples("without_ok")
    cost = second.correct.sum()-second.without_ok.sum()
    s = dict(positive=gate.sum(),initial0=gate[0],initial1=gate[1],
             direction=gate.sum()>=7 and gate.min()>=3,
             second=second.correct.sum(),second_without=second.without_ok.sum(),
             late=late.correct.sum(),late_without=late.without_ok.sum(),
             triples=full,triples_without=drop,dependence=cost>=2 and full-drop>=2,
             ties=(z.without==0).sum())
    return z,pd.DataFrame([s])


def audit():
    d,p,a = paired.data("gj")
    t,g,_ = co.audit(d,p,a,two=True,independent=True)
    z,s = diagnostic(d,a)
    s["behavior"] = all(g.values())
    s["retention"] = all(g.values()) and s.triples.iloc[0]>=15 and d.loc[d.episode.between(2,4),"correct"].sum()>=23
    return z,s,t


if __name__=="__main__":
    co.report(two=True,restricted=True,independent=True)
    z,s,t = audit()
    print(s.to_string(index=False))
    print(z[z.episode==2].to_string(index=False))
    z.to_csv("docs/49zzgj-terms.csv",index=False)
    s.to_csv("docs/49zzgj-summary.csv",index=False)
