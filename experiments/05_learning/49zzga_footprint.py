"""Fixed-spike input reduction and separate readout masking."""
from importlib import import_module

import numpy as np
import pandas as pd

fz = import_module("49zzfz_spread")


def audit():
    p = fz.masks()
    e = pd.read_csv("docs/49zzfy-edges.csv")
    links = e[e.signed!=0].groupby("target").pam.apply(set).to_dict()
    p["model_shared"] = [bool(links.get(k,set())&links.get(m,set())) for k,m in zip(p.kc,p.mbon)]
    d = pd.read_csv("docs/49zzcs-results.csv")
    lock = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip")
    kc = pd.read_csv("docs/49zzcg-kcs.csv")
    np.testing.assert_array_equal(kc.root_id.to_numpy()[p["index"]],p.kc)
    mb = fz.fy.nodes()[1]
    np.testing.assert_array_equal(lock.feature[:30].astype("int64"),mb.root)
    idx = pd.Index(mb.root).get_indexer(p.mbon)
    beta = lock.beta.to_numpy()
    reader = beta[idx]!=0
    with np.load("docs/49zzcs-replay.npz") as f:
        obs,diag,w,final = (f[k] for k in ["obs","diag","traces","final"])
    with np.load("docs/49zzw-replay.npz") as f:
        centered = obs-f["center"][diag[:,:,0].astype(int)]
    eligible = (centered[:,0]!=centered[:,1]).any(0)
    active = obs.any((0,1))
    changed = (fz.scale(4*final)!=fz.scale(4*w)).any(0)
    loss = (obs.sum(1)*(1-fz.scale(4*w))).sum(0)[p["index"]]*p.weight.to_numpy()
    kc_score = sum(obs[:,:,kc.side==side].sum(2)*beta[30+j] for j,side in enumerate(["left","right"]))
    late = (d.offset>=2)&d.correct
    rows,choices = [],[]
    for name in ["all","either","shared","model_shared","kc_only"]:
        m = np.full(len(p),name=="all") if name in ["all","kc_only"] else p[name].to_numpy()
        keep = np.isin(mb.root,p.mbon[m])
        scores = kc_score+diag[:,:,1:]@(beta[:30]*keep)
        choice = d["first"].to_numpy()^(scores[:,1]>scores[:,0]).astype(int)
        if name=="all":
            np.testing.assert_allclose(scores,d[["first_score","second_score"]],atol=1e-7,rtol=0)
            np.testing.assert_array_equal(choice,d.chosen)
        same = choice==d.chosen
        choices.append([name,keep.sum(),(keep&(beta[:30]!=0)).sum(),same.sum(),late.sum(),(same&late).sum(),
                        (scores[:,0]==scores[:,1]).sum(),same.mean()>=.95 and same[late].all()])
        ids = np.unique(p["index"][m])
        for group,g in [("left",p.side=="left"),("right",p.side=="right"),("reader",reader)]:
            fraction = loss[m&g].sum()/loss[g].sum()
            rows.append([name,group,(m&g).sum(),len(ids),active[ids].sum(),eligible[ids].sum(),changed[ids].sum(),
                         loss[m&g].sum(),fraction,fraction>=.8])
    return (pd.DataFrame(rows,columns="mask group pairs all_kcs active eligible changed reduction fraction passed".split()),
            pd.DataFrame(choices,columns="mask targets reader agreement late retained ties passed".split()))


if __name__=="__main__":
    r,s = audit()
    print(r.to_string(index=False))
    print(s.to_string(index=False))
    r.to_csv("docs/49zzga-drive.csv",index=False)
    s.to_csv("docs/49zzga-choices.csv",index=False)
