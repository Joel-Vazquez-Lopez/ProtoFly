"""Diagnostic replacement of individual DPM input trajectories."""
from importlib import import_module

import numpy as np
import pandas as pd

en = import_module("49zzen_apl")
em = en.em
PARTS = ["positive","apl","other","state"]


def components():
    with np.load("docs/49zzem-replay.npz") as f:
        v,g = f["v"],f["g"]
    t = np.arange(1,9001)
    z = np.zeros((64,2,4,9000))
    for h,i,kicks in em.trains():
        z[i,h,:3] = em.response(kicks[:,999:])
        z[i,h,3] = (v[i,h,999]+52)*em.A**t+g[i,h,999]*(em.A**t-em.B**t)/3
    np.testing.assert_allclose(z.sum(2)-52,v[:,:,1000:],rtol=0,atol=1e-6)
    return z.reshape(2,2,2,8,2,4,9000)


def audit():
    z = components()
    x = z.mean(-1)
    x = np.concatenate([x,x.sum(-1,keepdims=True)],axis=-1)
    rows,tests = [],[]
    for h,side in enumerate(en.MODES[:2]):
        for j,key in enumerate(PARTS+["total"]):
            y = x[...,h,j]
            for k,tag in enumerate(["bp","bs"]):
                noise = abs(y[k,0]-y[k,1]).mean()
                for r,run in enumerate(["dh","dj"]):
                    delta = y[k,r,0]-y[k,r,1]
                    sign = np.sign(delta.mean())
                    ok = sign*delta>0
                    passed = (abs(delta.mean())>=.1 and abs(delta.mean())>noise and
                              ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3)
                    rows.append([side,key,tag,run,delta.mean(),abs(delta).mean(),noise,ok.sum(),
                                 ok[::2].sum(),ok[1::2].sum(),sign if passed else 0])
    reference = pd.read_csv("docs/49zzen-bounds.csv")
    for h,side in enumerate(en.MODES[:2]):
        native = z[...,h,:,:]
        common = native.mean((2,3),keepdims=True)
        for condition,sel in [("native",np.ones(4,bool))]+[
                (mode+"_"+part,(np.arange(4)==j) if mode=="only" else (np.arange(4)!=j))
                for mode in ["only","hold"] for j,part in enumerate(PARTS)]:
            data = np.where(sel[:,None],native,common)
            gap = 7-data.sum(-2)
            effect = -data[...,1,:]
            assert effect.min()>=-1e-8
            ratio = np.divide(gap,effect,out=np.full_like(gap,np.inf),where=effect>0)
            critical = np.where(gap.min(-1)<0,-1.,ratio.min(-1))
            for k,tag in enumerate(["bp","bs"]):
                for r,run in enumerate(["dh","dj"]):
                    c,d = critical[k,r]
                    lo,hi = sorted(c)[6],min(1.,sorted(d)[1])
                    if condition=="native":
                        ref = reference[(reference["mode"]==side)&(reference.tag==tag)&(reference.run==run)]
                        np.testing.assert_allclose([lo,hi],ref[["lower","upper"]].to_numpy()[0],atol=1e-8,rtol=0)
                    feasible = hi>=0 and lo<hi
                    if feasible:
                        reduction = max(0.,(lo+hi)/2)
                        hit = (gap[k,r]<reduction*effect[k,r]).any(-1)
                        for ok in [hit[0],~hit[1]]:
                            assert ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3
                    tests.append([side,condition,tag,run,lo,hi,feasible])
    d = pd.DataFrame(rows,columns="side part tag run delta magnitude noise wins even odd direction".split())
    q = pd.DataFrame(tests,columns="side condition tag run lower upper feasible".split())
    s = q.groupby(["side","condition"],as_index=False).agg(lower=("lower","max"),upper=("upper","min"),sets=("feasible","sum"))
    s["passed"] = (s.upper>=0)&(s.lower<s.upper)
    return d,q,s


if __name__=="__main__":
    d,q,s = audit()
    print(d.groupby(["side","part"]).agg(dict(delta="mean",magnitude="mean",noise="mean",direction=["min","max"])))
    print(s.to_string(index=False))
    for k,g in [("effects",d),("bounds",q),("summary",s)]:
        g.to_csv("docs/49zzeo-"+k+".csv",index=False)
