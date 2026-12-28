"""Fresh first-update margin contrasts."""
from importlib import import_module

import numpy as np
import pandas as pd

gq = import_module("49zzgq_onestep")


def audit(**data):
    d,_ = gq.audit(**data)
    signs = 1-2*((np.arange(65536)[:,None]>>np.arange(16))&1)
    pairs = [("gj","gk"),("gj","gm"),("gj","go"),("gk","go"),("gm","go")]
    rows = []
    for left,right in pairs:
        loss = d[left+"_margin"]-d[right+"_margin"]
        null = signs@loss.to_numpy()
        p = (np.abs(null)>=abs(null[0])-1e-12).mean()
        adjusted = min(1.,p*len(pairs))
        wins = (loss>0).groupby(d.initial).sum()
        passed = loss.mean()>0 and wins.sum()>=12 and wins.min()>=5 and adjusted<=.05
        rows.append([left,right,loss.mean(),*loss.groupby(d.initial).mean(),loss[d.received].mean(),
                     loss[~d.received].mean(),*wins,wins.sum(),p,adjusted,passed])
    lock = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip")
    ids = pd.Index(lock.feature).get_indexer([str(gq.live.LEADER),str(gq.live.PEER)])
    assert (ids>=0).all() and (ids<30).all()
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    x = np.concatenate([data["diag"][:,:,:,1:]]+[data["obs"][:,:,:,sides==s].sum(3,keepdims=True)
                                                  for s in ["left","right"]],axis=3).astype(float)
    direction = np.where(d.next_first==d.initial,-1,1)
    terms = (x[:,:,1]-x[:,:,0])*lock.beta.to_numpy()*direction[:,None,None]
    diff = terms[:,1]-terms[:,4]
    z = d[["history","initial","received","gj_margin","go_margin"]].copy()
    z["leader"],z["peer"] = diff[:,ids].T
    z["other"] = diff[:,np.setdiff1d(np.arange(30),ids)].sum(1)
    z["kc"] = diff[:,30:].sum(1)
    np.testing.assert_allclose(z[["leader","peer","other","kc"]].sum(1),z.gj_margin-z.go_margin,atol=1e-7,rtol=0)
    z["restored"] = z.go_margin+z.leader+z.peer
    return pd.DataFrame(rows,columns="left right mean dm1 dm4 rewarded unrewarded wins0 wins1 wins p adjusted passed".split()),z


if __name__=="__main__":
    with np.load("docs/49zzgq-replay.npz") as f:
        s,z = audit(**f)
    print(s.to_string(index=False))
    print(z.iloc[:,3:].mean())
    print("restored",(z.restored>0).sum(),"lost",((z.go_margin>0)&(z.restored<=0)).sum())
    s.to_csv("docs/49zzgr-summary.csv",index=False)
    z.to_csv("docs/49zzgr-terms.csv",index=False)
