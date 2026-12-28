"""Episode-two matched-memory contrasts across both right MBON07 freezes."""
from importlib import import_module

import numpy as np
import pandas as pd

gm = import_module("49zzgm_peer")


def audit():
    lock = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip")
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    beta = lock.beta.to_numpy()
    idx = pd.Index(lock.feature).get_indexer([str(gm.live.LEADER),str(gm.live.PEER)])
    assert (idx>=0).all() and (idx<30).all()
    other = np.setdiff1d(np.arange(30),idx)
    terms = {}
    for key,tag in zip(["baseline","leader","peer","joint"],["gj","gk","gm","go"]):
        d,_,a = gm.paired.data(tag)
        first = d.episode==1
        sec = d.episode==2
        before = d.loc[first,["history","contact","stimulus","left","right"]]
        order = d.loc[sec,["history","initial","first","layout","sugar","seed"]]
        if key=="baseline":
            ref,ref_before,ref_order = a,before,order
            z = order.reset_index(drop=True)
            assert len(z)==8 and z.history.nunique()==8
        pd.testing.assert_frame_equal(before,ref_before)
        pd.testing.assert_frame_equal(order,ref_order)
        for k,m in [("obs",first),("diag",first),("final",first),("traces",sec)]:
            np.testing.assert_array_equal(a[k][m],ref[k][m])
        np.testing.assert_array_equal(a["traces"][sec],a["final"][first])
        x = np.concatenate([a["diag"][sec,:,1:]]+[a["obs"][sec][:,:,sides==s].sum(2,keepdims=True)
                                                  for s in ["left","right"]],axis=2).astype(float)
        np.testing.assert_allclose(x@beta,d.loc[sec,["first_score","second_score"]],atol=1e-7,rtol=0)
        v = (x[:,1]-x[:,0])*beta*np.where(z["first"]==z.sugar,-1,1)[:,None]
        terms[key] = np.column_stack([v[:,idx],v[:,other].sum(1),v[:,30:].sum(1)])
        z[key] = terms[key].sum(1)
        np.testing.assert_array_equal(z[key]>0,d.loc[sec,"correct"])
    z["new_miss"] = (z.leader>0)&(z.peer>0)&(z.joint<=0)
    z["additive"] = z.leader+z.peer-z.baseline
    residual = terms["joint"]-terms["leader"]-terms["peer"]+terms["baseline"]
    for i,name in enumerate(["leader","peer","other","kc"]):
        z["residual_"+name] = residual[:,i]
    np.testing.assert_allclose(z.joint-z.additive,residual.sum(1),atol=1e-12)
    rows = []
    def evaluate(key,margin,ok,lost):
        n = [ok[z.initial==j].sum() for j in [0,1]]
        ties = (margin==0).sum()
        rows.append([key,*n,sum(n),ties,lost,sum(n)>=7 and min(n)>=3 and not ties and not lost])
    evaluate("additive",z.additive,(z.additive*z.joint)>0,0)
    for name,ids in dict(leader=[0],peer=[1],pair=[0,1],remaining=[2,3]).items():
        margin = z.joint+(terms["baseline"]-terms["joint"])[:,ids].sum(1)
        z["restore_"+name] = margin
        evaluate(name,margin,margin>0,((z.joint>0)&(margin<=0)).sum())
    return z,pd.DataFrame(rows,columns="check initial0 initial1 hits ties lost passed".split())


if __name__=="__main__":
    z,s = audit()
    print(z.iloc[:,6:16].to_string(index=False))
    print(s.to_string(index=False))
    z.to_csv("docs/49zzgp-margins.csv",index=False)
    s.to_csv("docs/49zzgp-summary.csv",index=False)
