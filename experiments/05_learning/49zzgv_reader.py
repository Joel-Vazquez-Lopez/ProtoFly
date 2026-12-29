"""Screen a fixed MBON-only reader on archived observations."""
from importlib import import_module

import numpy as np
import pandas as pd

paired = import_module("49zzgg_compare")
gs = import_module("49zzgs_pair")


def audit():
    beta = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip").beta.to_numpy()
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    with np.load("docs/49zzgs-replay.npz") as f:
        data = dict(f)
    q,_,_ = gs.audit(**data)
    rows,summary,changes = [],[],[]
    for mode in ["original","mbon"]:
        scores = data["scores"][:,1:] if mode=="original" else data["diag"][:,1:,:,1:]@beta[:30]
        hits = {}
        for j,key in enumerate(gs.LABELS):
            choice = q.next_first ^ scores[:,j].argmax(1)
            ok = choice==q.initial
            if mode=="original":
                np.testing.assert_array_equal(ok,q[key])
            ties = (scores[:,j,0]==scores[:,j,1]).sum()
            counts = ok.groupby(q.initial).sum()
            rows.append([mode,key,ok.sum(),*counts,ties,(ok!=q[key]).sum()])
            hits[key] = (ok.sum(),counts.min(),ties)
            for i in q.index[ok!=q[key]]:
                changes.append(["gs_"+key,i,q.history[i],2,q.initial[i],1-choice[i],choice[i]])
        for tag,key in [("gj","baseline"),("gt","pair"),("go","ten")]:
            d,_,a = paired.data(tag)
            mb = a["diag"][:,:,1:]@beta[:30]
            kc = sum(a["obs"][:,:,sides==s].sum(2)*beta[30+j] for j,s in enumerate(["left","right"]))
            v = mb+kc if mode=="original" else mb
            choice = d["first"] ^ v.argmax(1)
            if mode=="original":
                np.testing.assert_allclose(v,d[["first_score","second_score"]],atol=1e-7,rtol=0)
                np.testing.assert_array_equal(choice,d.chosen)
            for i in d.index[choice!=d.chosen]:
                changes.append([tag,i,d.history[i],d.episode[i],d.sugar[i],d.chosen[i],choice[i]])
            ok = choice==d.sugar
            late = d.assign(hit=ok).query("offset>=2")
            arms = late.groupby("arm").hit.sum()
            triples = late.groupby(["initial","history","offset"]).hit.all()
            acq = ok[d.episode.between(2,4)].sum()
            stable = ok[d.offset==-1].sum()
            returns = ok[(d.offset==1)&(d.arm=="omit")].sum()
            ties = (v[:,0]==v[:,1]).sum()
            n,m,t = hits[key]
            by_odor = triples.groupby(level=0).sum()
            minimum = triples.groupby(level=1).sum().min()
            passed = (not (ties or t or hits["none"][2]) and acq>=20 and min(stable,returns)>=7 and
                      arms.min()>=14 and triples.sum()>=12 and by_odor.min()>=6 and minimum>=1 and
                      n>=14 and m>=7 and n-hits["none"][0]>=4)
            summary.append([mode,tag,ok.sum(),ties,(choice!=d.chosen).sum(),acq,stable,returns,
                            *arms,triples.sum(),*by_odor,minimum,passed])
    return (pd.DataFrame(rows,columns="mode group hits dm1 dm4 ties changed".split()),
            pd.DataFrame(summary,columns="mode tag hits ties changed acquisition stable returns move omit stay triples dm1 dm4 minimum passed".split()),
            pd.DataFrame(changes,columns="tag trial history episode sugar original mbon".split()))


if __name__=="__main__":
    for key,d in zip(["first","summary","changes"],audit(),strict=True):
        if key!="changes":
            print(d.to_string(index=False))
        d.to_csv("docs/49zzgv-"+key+".csv",index=False)
