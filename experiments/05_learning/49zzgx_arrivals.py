"""Positive arrival contrasts at the strongest common right MBON07 source."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter

fs = import_module("49zzfs_silence")


def audit():
    d,_ = import_module("49zzgw_pam").audit()
    root, = d.loc[d.leader,"pam"].unique()
    pam,ids,mat = fs.ei.layout()
    i = pam.index[pam.root==root].item()
    j = mat[i].indices
    weights = mat[i].data
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    counts,peaks = [],[]
    with np.load("docs/49zzfs-replay.npz") as f:
        for ev in np.split(f["events"],np.cumsum(f["lengths"])[:-1]):
            c,t = ev.T
            counts.append(np.bincount(c,minlength=len(ids))[j])
            kicks = np.bincount(t,weights=mat[i].toarray().ravel()[c],minlength=9981)
            peaks.append(lfilter([(a-b)/3],[1,-a-b,a*b],kicks).max())
    counts = np.asarray(counts)
    drive = counts@weights
    with np.load("docs/49zzfs-metrics.npz") as f:
        for name,val in [("drive",drive),("peak",peaks)]:
            np.testing.assert_allclose(val,f[name][:,i],atol=1e-7,rtol=0)
        assert not f["actual"][:,i].any()
    x = np.column_stack([counts,drive,peaks])
    q = fs.panels(x)
    s = pd.DataFrame(dict(feature=[str(k) for k in ids[j]]+["drive","peak"],
                          minimum=x.min(0),maximum=x.max(0)))
    for group,v in q.items():
        s[group] = v.mean(0)
    inc,dec = [],[]
    for key,left,right in [("A","A_c","A_d"),("B","B_c","B_d"),("full","full_c","full_d"),("omit","full_c","omit")]:
        diff = (q[left]-q[right]).reshape(2,8,-1)
        inc.append(fs.reliable(diff>0))
        dec.append(fs.reliable(diff<0))
        for h,v in enumerate(diff):
            s[key+str(h)+"_wins"] = (v>0).sum(0)
            s[key+str(h)+"_ties"] = (v==0).sum(0)
    s["increase"],s["decrease"] = np.all(inc,0),np.all(dec,0)
    threshold = max(q[k][:,-1].max() for k in ["A_d","B_d","full_d","omit"])
    positive = np.concatenate([q[k][:,-1] for k in ["A_c","B_c","full_c"]]).reshape(6,8)
    hits = positive>threshold
    g = pd.DataFrame([dict(root=root,threshold=threshold,hits=hits.sum(),passed=fs.reliable(hits))])
    return s,g


if __name__=="__main__":
    s,g = audit()
    print(s.iloc[:,:10].to_string(index=False))
    print(s[["increase","decrease"]].sum())
    print(g.to_string(index=False))
    s.to_csv("docs/49zzgx-inputs.csv",index=False)
    g.to_csv("docs/49zzgx-threshold.csv",index=False)
