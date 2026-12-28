"""Cross-cohort, opposite-subset temporal transfer."""
from importlib import import_module

import numpy as np
import pandas as pd

fn = import_module("49zzfn_signed")


def audit(n,events,lengths):
    assert len(lengths)==64 and lengths.sum()==len(events)
    flips = 1-2*((np.arange(65536)[:,None]>>np.arange(16))&1)
    summary,detail = [],[]
    for label,mask in [("PAM",n.pam),("CB0573",n.root.isin(fn.CB))]:
        assert mask.sum()==(307 if label=="PAM" else 2)
        bins = np.zeros((64,len(n),10),int)
        for k,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
            j,t = ev.T
            np.add.at(bins[k],(j,t//1000),1)
        x = bins[:,mask].reshape(16,2,2,-1,10)
        d = x[:,:,0]-x[:,:,1]
        for mode,z in [("centered",10*d-d.sum(-1,keepdims=True)),("raw",d)]:
            v = z.reshape(16,2,-1)
            cross = np.stack([v[:8,i]@v[8:,1-i].T for i in range(2)])
            scores = np.stack([cross.sum(2).T,cross[::-1].sum(1).T])
            null = 2*((flips[:,:8]@cross.sum(0))*flips[:,8:]).sum(1)
            assert null[0]==scores.sum() and null[-1]==null[0]
            p = (null>=null[0]).mean()
            summary.append([label,mode,*(scores>0).sum(1).ravel(),scores.sum(),p,fn.gate(scores) and p<=.05])
            for i,h,j in np.ndindex(scores.shape):
                detail.append([label,mode,["co","cs"][i],h,"AB"[j],scores[i,h,j]])
    return (pd.DataFrame(summary,columns="group mode co_A co_B cs_A cs_B statistic p passed".split()),
            pd.DataFrame(detail,columns="group mode cohort history subset score".split()))


if __name__=="__main__":
    with np.load("docs/49zzfn-replay.npz") as f:
        s,d = audit(pd.read_csv("docs/49zzfn-nodes.csv"),**f)
    print(s.to_string(index=False))
    s.to_csv("docs/49zzfr-summary.csv",index=False)
    d.to_csv("docs/49zzfr-scores.csv",index=False)
