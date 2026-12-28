"""Cross-cohort discrimination and paired max-statistic reference."""
from importlib import import_module

import numpy as np
import pandas as pd

ep = import_module("49zzep_arrivals")


def design():
    with np.load("docs/49zzep-replay.npz") as f:
        ids = f["ids"]
        ev = np.split(f["events"],np.cumsum(f["lengths"])[:-1])
    x = np.zeros((64,len(ids),10))
    for i,events in enumerate(ev):
        src,t = events.T
        m = t<9982
        np.add.at(x[i],(src[m],(t[m]+18)//1000),1)
    x = x.reshape(2,2,2,8,len(ids),10)
    edges = pd.read_csv("docs/49zzeb-edges.csv")
    nodes = pd.read_csv("docs/49zzeb-nodes.csv").set_index("root")
    groups = {"all":np.isin(ids,edges.source)}
    for side in ["left","right"]:
        e = edges[edges.target.map(nodes.side)==side]
        groups[side] = np.isin(ids,e.source)
        for label,sign in [("positive",1),("negative",-1)]:
            groups[side+"_"+label] = np.isin(ids,e.loc[e.weight*sign>0,"source"])
    groups["CB0573"] = np.isin(ids,ep.CB)
    return x[:,:,0]-x[:,:,1],groups


def similarity(x):
    # The Cartesian product of 256 signs per cohort keeps each history intact.
    signs = 1.-2*((np.arange(256)[:,None]>>np.arange(8))&1)
    a,b = x.mean(1)
    def norm2(y):
        return np.maximum(0,(signs@(y@y.T)*signs).sum(1))
    denom = np.sqrt(np.outer(norm2(a),norm2(b)))
    dot = signs@(a@b.T)@signs.T
    result = np.divide(dot,denom,out=np.zeros_like(dot),where=denom>0)
    assert np.abs(result).max()<=1+1e-10
    direct = a.sum(0)@b.sum(0)
    np.testing.assert_allclose(dot[0,0],direct,rtol=0,atol=1e-8)
    return result.ravel()


def audit():
    diff,groups = design()
    rows,perms = [],{}
    for group,mask in groups.items():
        x = diff[:,:,:,mask].reshape(2,2,8,-1)
        for k,tag in enumerate(["bp","bs"]):
            template = x[1-k,0].mean(0)
            for r,run in enumerate(["dh","dj"]):
                scores = x[k,r]@template
                ok = scores>0
                passed = scores.mean()>0 and ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3
                rows.append([group,tag,run,mask.sum(),*scores,scores.mean(),ok.sum(),ok[::2].sum(),ok[1::2].sum(),passed])
        perms[group] = similarity(x)
    d = pd.DataFrame(rows,columns=["group","held","run","sources",*map(str,range(8)),"mean","wins","even","odd","passed"])
    maximum = np.max([v for key,v in perms.items() if key!="CB0573"],axis=0)
    results = []
    for group,v in perms.items():
        reference = v if group=="CB0573" else maximum
        p = np.mean(reference>=v[0]-1e-12)
        sets = d[d.group==group].passed.sum()
        results.append([group,v[0],np.mean(v>=v[0]-1e-12),p,sets,p<=.05 and sets==4])
    return d,pd.DataFrame(results,columns="group cosine raw_p adjusted_p sets passed".split())


if __name__=="__main__":
    d,s = audit()
    print(d.pivot(index="group",columns=["held","run"],values="wins"))
    print(s.to_string(index=False))
    d.to_csv("docs/49zzeq-scores.csv",index=False)
    s.to_csv("docs/49zzeq-summary.csv",index=False)
