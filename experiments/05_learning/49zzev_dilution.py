"""Measure cancellation and trial variability in the fixed projection."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

er = import_module("49zzer_distance")


def data():
    e = pd.read_csv("docs/49zzeu-edges.csv")
    with np.load("docs/49zzes-replay.npz") as f:
        ids,x,sel = f["ids"],f["diff"].astype(float),f["responsive"]
    with np.load("docs/49zzet-replay.npz") as f:
        targets,active,ref = f["ids"],f["active"],f["matrices"][6]
    u,v = pd.Index(ids).get_indexer(e.source),pd.Index(targets).get_indexer(e.target)
    assert (v>=0).all()
    m = u>=0
    mat = csr_matrix((e.weight.to_numpy()[m],(v[m],u[m])),shape=(len(targets),len(ids)))
    return ids,x,sel,targets,active,ref,mat


def project(mat,x):
    return np.stack([mat@sample for sample in x])


def audit():
    ids,x,sel,targets,active,ref,mat = data()
    leader = pd.read_csv("docs/49zzeu-leaders.csv")
    keep = ~np.isin(ids,leader[leader.stage=="weighted"].root)
    retain = ~np.isin(targets,leader[leader.stage=="native"].root)
    assert (~keep).sum()==(~retain).sum()==10
    a = project(mat[:,sel],x[:,sel])
    b = project(mat[:,~sel],x[:,~sel])
    np.testing.assert_array_equal(er.gram(a+b),ref)
    def energy(y):
        return np.square(y).sum(-1).mean(0)
    def means(y):
        return np.square(y.mean(0)).sum(-1)
    detail = pd.DataFrame(dict(root=targets,active=active))
    for label,y in [("signal",a),("other",b),("total",a+b)]:
        detail[label] = energy(y)
        detail[label+"_mean"] = means(y)
        detail[label+"_residual"] = energy(y)-means(y)
    detail["cross"] = 2*(a*b).sum(-1).mean(0)
    detail["cross_mean"] = 2*(a.mean(0)*b.mean(0)).sum(-1)
    np.testing.assert_array_equal(detail.total,detail.signal+detail.other+detail.cross)
    np.testing.assert_allclose(detail.total_mean,detail.signal_mean+detail.other_mean+detail.cross_mean)
    groups = []
    for label,mask in [("all",np.ones(len(targets),bool)),("active",active),("silent",~active)]:
        d = detail[mask].drop(columns=["root","active"]).sum()
        groups.append(dict(group=label,**d.to_dict(),axis=1+d.cross_mean/(2*d.signal_mean),
                           canceled=d.total_mean<.5*d.signal_mean))
    rows,perms = [],[]
    def score(key,y):
        flat = y.reshape(32,-1)
        scores,passes,p = er.score(flat@flat.T)
        perms.append(p)
        rows.append([key,*(scores>0).sum(-1).ravel(),passes.sum(),p[0]])
    weighted = x*np.sqrt(np.asarray(mat.power(2).sum(axis=0)).ravel())[None,:,None]
    for key,mask in [("all",np.ones(len(ids),bool)),("responsive",sel),("remaining",~sel),("remove_sources",keep)]:
        score("weighted_"+key,weighted[:,mask])
        score("pooled_"+key,project(mat[:,mask],x[:,mask]))
    score("pooled_remove_targets",(a+b)[:,retain])
    s = pd.DataFrame(rows,columns="stage bp_dh bp_dj bs_dh bs_dj sets cosine".split())
    maximum = np.max(perms,axis=0)
    s["p"] = (maximum[None,:]>=s.cosine.to_numpy()[:,None]-1e-12).mean(1)
    s["passed"] = (s.sets==4)&(s.p<=.05)
    return detail,pd.DataFrame(groups),s


if __name__=="__main__":
    d,g,s = audit()
    print(g[["group","signal_mean","total_mean","signal_residual","total_residual","axis","canceled"]].to_string(index=False))
    print(s.to_string(index=False))
    for k,q in [("targets",d),("groups",g),("summary",s)]:
        q.to_csv("docs/49zzev-"+k+".csv",index=False)
