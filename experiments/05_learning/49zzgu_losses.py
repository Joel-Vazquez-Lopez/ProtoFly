"""Fixed-spike substitutions at the first divergence on each matched branch."""
from importlib import import_module

import numpy as np
import pandas as pd

gt = import_module("49zzgt_reversals")
live = gt.gm.live


def audit():
    z,_,_,_ = gt.audit()
    b,_,x = gt.paired.data("gj")
    d,_,a = gt.paired.data("gt")
    ix = set()
    for _,q in d.groupby("history"):
        for arm in ["move","omit","stay"]:
            for i in q.index[q.arm.isin(["prefix",arm])]:
                if d.chosen[i]!=b.chosen[i]:
                    ix.add(i)
                    break
                assert d.contact[i]==b.contact[i] and d.stimulus[i]==b.stimulus[i]
                assert (min(d.left[i],d.right[i])>=2)==(min(b.left[i],b.right[i])>=2)
    assert ix==set(z.index[z.first_split])
    model = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip")
    ids = model.feature.iloc[:30].astype("int64")
    pair = ids.isin(live.selected(pair_live=True))
    all12 = ids.isin(live.selected())
    assert pair.sum()==2 and all12.sum()==12
    groups = dict(pair=np.flatnonzero(pair),ten=np.flatnonzero(all12 & ~pair),
                  other=np.flatnonzero(~all12),kc=np.arange(30,32))
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    direction = np.where(b.chosen==b["first"],-1,1)

    def terms(q,r):
        counts = np.concatenate([r["diag"][:,:,1:]]+
            [r["obs"][:,:,sides==s].sum(2,keepdims=True) for s in ["left","right"]],axis=2).astype(float)
        v = (counts[:,1]-counts[:,0])*model.beta.to_numpy()*direction[:,None]
        np.testing.assert_allclose(v.sum(1),(q.second_score-q.first_score)*direction,rtol=0,atol=1e-7)
        return v

    base,limited = terms(b,x),terms(d,a)
    i = sorted(ix)
    r = z.loc[i,["history","episode","arm","offset","initial","miss"]].copy()
    r["trial"] = i
    r["trace_changes"] = (x["traces"][i]!=a["traces"][i]).sum(1)
    r["base"],r["limited"] = base[i].sum(1),limited[i].sum(1)
    assert (r.base>0).all() and (r.limited<0).all()
    r["first_loss"] = r.miss & ~r.history.where(r.miss).duplicated()
    r["stable_loss"] = r.miss & (r.offset==-1)
    assert r.first_loss.sum()==5 and r.stable_loss.sum()==2
    delta = base[i]-limited[i]
    rows = []
    for name,j in groups.items():
        r[name] = r.limited+delta[:,j].sum(1)
        for label,v in [(name,r[name])]+[(model.feature[k],r.limited+delta[:,k]) for k in j]:
            n = (v[r.first_loss]>0).sum()
            stable = (v[r.stable_loss]>0).sum()
            rows.append([name,label,n,stable,label==name and n>=4 and stable==2])
    np.testing.assert_allclose(r[list(groups)].sum(1)-3*r.limited,r.base,atol=1e-7,rtol=0)
    return r.reset_index(drop=True),pd.DataFrame(rows,columns="group feature restored stable priority".split())


if __name__=="__main__":
    r,s = audit()
    print(r.to_string(index=False))
    print(s[(s.group==s.feature)|(s.restored>0)].to_string(index=False))
    r.to_csv("docs/49zzgu-events.csv",index=False)
    s.to_csv("docs/49zzgu-summary.csv",index=False)
