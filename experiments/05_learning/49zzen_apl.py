"""Exact fixed-input first-crossing intervals under diminished APL drive."""
from importlib import import_module

import numpy as np
import pandas as pd

em = import_module("49zzem_native")
MODES = ["right","left","either","both"]


def thresholds():
    with np.load("docs/49zzem-replay.npz") as f:
        v,g = f["v"],f["g"]
    d,_,_ = em.audit(v,g)
    base = v[:,:,1000:]
    relief = np.zeros_like(base)
    for h,i,kicks in em.trains():
        relief[i,h] = -em.response(kicks[1,999:])
    assert relief.min()>=-1e-8
    for j,r in enumerate(em.el.DPM):
        np.testing.assert_allclose(relief[:,j].mean(1),-d[d.root==r].apl,atol=1e-6,rtol=0)
    ratio = np.divide(-45-base,relief,out=np.full_like(base,np.inf),where=relief>0)
    critical = ratio.min(2)
    assert (critical>0).all()
    return critical,base,relief


def summarize(critical,base=None,relief=None):
    labels = em.schedule()
    output,bounds,results = [],[],[]
    for mode,z in zip(MODES,[critical[:,0],critical[:,1],critical.min(1),critical.max(1)]):
        output.append(labels.assign(mode=mode,critical=z))
        points = np.unique(np.r_[0,z[(z>0)&(z<1)],1])
        mid = (points[:-1]+points[1:])/2
        fractions = np.r_[0,mid,1]
        hits = fractions[:,None]>z
        if base is not None:
            for fraction,expected in zip(fractions,hits):
                actual = (base+fraction*relief>-45).any(2)
                joint = dict(right=actual[:,0],left=actual[:,1],either=actual.any(1),both=actual.all(1))
                np.testing.assert_array_equal(expected,joint[mode])
        scores,passes = [],[]
        lower,upper = 0.,1.
        for (tag,run),q in labels.groupby(["tag","run"]):
            c,t = [q[q.panel==p].sort_values("history").index for p in ["LB3c","LB3d"]]
            assert len(c)==len(t)==8
            lo,hi = sorted(z[c])[6],min(1.,sorted(z[t])[1])
            lower,upper = max(lower,lo),min(upper,hi)
            def valid(x):
                return (x.sum(1)>=7)&(x[:,::2].sum(1)>=3)&(x[:,1::2].sum(1)>=3)
            ok = valid(hits[:,c])&valid(~hits[:,t])
            np.testing.assert_array_equal(ok,(fractions>lo)&(fractions<=hi))
            bounds.append([mode,tag,run,lo,hi,lo<hi,hits[-1,c].sum(),hits[-1,t].sum()])
            scores.append(hits[:,c].sum(1)+(~hits[:,t]).sum(1))
            passes.append(ok)
        worst = np.min(scores,axis=0)
        passed = np.all(passes,axis=0)
        assert passed.any()==(lower<upper)
        best = worst.argmax()
        results.append([mode,lower,upper,lower<upper,worst[best],fractions[best],
                        np.sum(passes,axis=0).max(),hits[-1].sum()])
    return (pd.concat(output,ignore_index=True),
            pd.DataFrame(bounds,columns="mode tag run lower upper possible full_c full_d".split()),
            pd.DataFrame(results,columns="mode lower upper passed best_worst fraction best_sets full_total".split()))


if __name__=="__main__":
    d,b,s = summarize(*thresholds())
    print(b.to_string(index=False))
    print(s.to_string(index=False))
    for k,q in [("trials",d),("bounds",b),("summary",s)]:
        q.to_csv("docs/49zzen-"+k+".csv",index=False)
