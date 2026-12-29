"""One-contact sufficiency and independent replication of the margin contrast."""
from importlib import import_module

import numpy as np
import pandas as pd

gq = import_module("49zzgq_onestep")
LABELS = ["baseline","pair","ten","none"]


def sign_p(x):
    assert x.shape==(16,)
    signs = 1-2*((np.arange(65536)[:,None]>>np.arange(16))&1)
    null = signs@x
    return (np.abs(null)>=abs(null[0])-1e-12).mean()


def audit(**data):
    d = gq.decisions(**data,pair_only=True)
    rows = []
    for name in LABELS:
        y = d[name]
        m = d[name+"_margin"]
        rows.append([name,y.sum(),*y.groupby(d.initial).sum(),y[d.received].sum(),y[~d.received].sum(),
                     m.mean(),*m.groupby(d.initial).mean(),(m==0).sum()])
    s = pd.DataFrame(rows,columns="group hits dm1 dm4 rewarded unrewarded mean mean_dm1 mean_dm4 ties".split())
    valid = (d.detected==d.received).all() and d.up.min()>=.8 and d.baseline.groupby(d.initial).sum().min()>=7
    gain = d.pair.astype(int)-d.none.astype(int)
    loss = d.baseline_margin-d.ten_margin
    p = np.array([sign_p(gain.to_numpy()),sign_p(loss.to_numpy())])
    order = np.argsort(p)
    adjusted = np.empty(2)
    adjusted[order] = np.minimum(1,np.maximum.accumulate(p[order]*[2,1]))
    sufficient = (valid and d.pair.groupby(d.initial).sum().min()>=7 and
                  d.baseline.sum()-d.pair.sum()<=2 and gain.sum()>=4)
    direction = valid and loss.mean()>0 and (loss>0).sum()>=12 and (loss>0).groupby(d.initial).sum().min()>=5
    gates = pd.DataFrame(dict(test=["pair_vs_none","baseline_vs_ten"],intact=valid,
                              effect=[gain.sum(),loss.mean()],wins=[(gain>0).sum(),(loss>0).sum()],
                              criteria=[sufficient,direction],p=p,holm=adjusted))
    gates["supported"] = gates.criteria&(gates.p<=.05)
    gates["joint"] = gates.criteria&(gates.holm<=.05)
    return d,s,gates


if __name__=="__main__":
    data = gq.collect(pair_only=True)
    d,s,g = audit(**data)
    print(s.to_string(index=False))
    print(g.to_string(index=False))
    print("first rewards",d.received.sum(),"upright",d.up.min())
    for name,q in [("trials",d),("summary",s),("gates",g)]:
        q.to_csv("docs/49zzgs-"+name+".csv",index=False)
    np.savez_compressed("docs/49zzgs-replay.npz",**data)
