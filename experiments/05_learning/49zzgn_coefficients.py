"""Fixed-spike reader controls for the two right MBON07 cells."""
from importlib import import_module

import numpy as np
import pandas as pd

paired = import_module("49zzgg_compare")
live = import_module("49zzgg_live")


def audit():
    lock = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip")
    side = pd.read_csv("docs/49zzcg-kcs.csv").side
    beta = lock.beta.to_numpy()
    idx = pd.Index(lock.feature).get_indexer([str(live.LEADER),str(live.PEER)])
    assert (idx>=0).all() and (idx<30).all()
    equal,swap = beta.copy(),beta.copy()
    equal[idx] = beta[idx].mean()
    swap[idx] = beta[idx[::-1]]
    rows,first = [],[]
    for tag in ["gj","gk","gm"]:
        d,_,a = paired.data(tag)
        x = np.concatenate([a["diag"][:,:,1:]]+[a["obs"][:,:,side==k].sum(2,keepdims=True)
                                                  for k in ["left","right"]],axis=2).astype(float)
        for label,coeff in [("original",beta),("equal",equal),("swap",swap)]:
            scores = x@coeff
            choice = d["first"]^scores.argmax(1)
            if label=="original":
                np.testing.assert_allclose(scores,d[["first_score","second_score"]],atol=1e-7,rtol=0)
                np.testing.assert_array_equal(choice,d.chosen)
            ok = choice==d.sugar
            late = d[d.offset>=2].assign(hit=ok[d.offset>=2])
            triples = late.groupby(["history","offset"]).hit.all()
            rows.append([tag,label,*coeff[idx],(d.chosen==choice).sum(),(scores[:,0]==scores[:,1]).sum(),
                         ok[d.episode==2].sum(),ok[d.episode.between(2,4)].sum(),late.hit.sum(),triples.sum()])
        if tag=="gj":
            base,original = d,x
            continue
        j = idx[0 if tag=="gk" else 1]
        for h,q in d.groupby("history"):
            changed = q[q.chosen!=base.chosen.loc[q.index]]
            if changed.empty:
                continue
            tied = changed[changed.episode==changed.episode.min()]
            i = tied.index[0]
            for frame in [base,d]:
                assert (frame.loc[tied.index,["seed","first","first_score","second_score"]].nunique()==1).all()
            prior = q[(q.episode<d.episode[i])&q.arm.isin(["prefix",d.arm[i]])].index
            for key in ["chosen","stimulus","contact"]:
                np.testing.assert_array_equal(base.loc[prior,key],d.loc[prior,key])
            sign = 1 if base["first"][i]!=base.chosen[i] else -1
            old = sign*(original[i,1,j]-original[i,0,j])
            new = sign*(x[i,1,j]-x[i,0,j])
            margin = sign*(d.second_score[i]-d.first_score[i])
            restored = margin+(old-new)*beta[j]
            first.append([tag,h,i,d.episode[i],d.arm[i],old,new,new-old,(new-old)*beta[j],margin,restored,restored>0])
    s = pd.DataFrame(rows,columns="tag mode leader peer agreement ties second acquisition late triples".split())
    f = pd.DataFrame(first,columns="tag history trial episode arm original frozen change weighted margin restored success".split())
    return s,f


if __name__=="__main__":
    s,f = audit()
    print(s.to_string(index=False))
    print(f.to_string(index=False))
    s.to_csv("docs/49zzgn-summary.csv",index=False)
    f.to_csv("docs/49zzgn-first.csv",index=False)
