"""One-contact transfer with the archived mean difference templates."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

ex = import_module("49zzex_gng")
er = ex.et.er
NAMES = ["distance_two","direct","GNG","LAL119","output","CB0573"]


def features():
    roots,_,_,_,_,dist = er.graph()
    targets,_,_,_,g = ex.regional()
    cb = np.isin(roots,er.eq.ep.CB)
    second = (dist==2)&~cb
    u,v = np.searchsorted(roots,g.source),pd.Index(targets).get_indexer(g.target)
    assert second[u].all() and (v>=0).all()
    projection = csr_matrix((g.signed.to_numpy(),(v,u)),shape=(len(targets),len(roots)))
    def transform(c,t):
        x = np.zeros((len(roots),10),int)
        m = t<9982
        np.add.at(x,(c[m],(t[m]+18)//1000),1)
        part = projection@x
        return [z.ravel() for z in [x[second],x[dist==1],part,part[targets==ex.LEADER],
                                      x[np.searchsorted(roots,targets)],x[cb]]]
    return transform


def contacts(transform):
    for tag in ["bp","bs","co","cs"]:
        for h in range(8):
            for panel in ["LB3c","LB3d"]:
                if tag in ["bp","bs"]:
                    with np.load(f"results/exp49zzdh_49zz{tag}_{panel}_{h}.npz") as r:
                        yield transform(r["cells"],r["times"])
                else:
                    with np.load(f"results/exp49zzfa_{tag}_{h}.npz") as r:
                        yield transform(r[panel+"_cells"],r[panel+"_ticks"])


def collect():
    samples = list(contacts(features()))
    return [np.stack(parts).astype(float) for parts in zip(*samples)]


def grams(samples):
    return np.stack([x@x.T for x in samples])


def audit(matrix):
    assert matrix.shape==(6,64,64)
    np.testing.assert_array_equal(matrix,matrix.transpose(0,2,1))
    diff = np.kron(np.eye(32),[[1.,-1.]])
    with np.load("docs/49zzfa-replay.npz") as f:
        np.testing.assert_array_equal(diff@matrix@diff.T,f["grams"])
    coef = np.tile([1.,-1.],16)/16
    raw = matrix[:,:,:32]@coef
    center = raw[:,:32].mean(1)
    margin = (raw[:,32:]-center[:,None]).reshape(6,16,2)
    labels = np.array([1.,-1.])
    correct = (margin*labels>0)
    reverse = (margin*labels<0)
    swap = ((np.arange(65536)[:,None]>>np.arange(16))&1).astype(float)
    perms = (1-swap)@correct.sum(2).T+swap@reverse.sum(2).T
    maximum = perms[:,:5].max(1)
    rows,summary = [],[]
    for j,key in enumerate(NAMES):
        valid = True
        for k,tag in enumerate(["co","cs"]):
            for p,panel in enumerate(["LB3c","LB3d"]):
                x = margin[j,k*8:k*8+8,p]
                ok = x*labels[p]>0
                passed = ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3
                rows.append([key,tag,panel,*x,ok.sum(),ok[::2].sum(),ok[1::2].sum(),passed])
                valid &= passed
        ref = maximum if j<5 else perms[:,j]
        prob = np.mean(ref>=perms[0,j])
        summary.append([key,center[j],correct[j].sum(),(margin[j]==0).sum(),prob,valid,valid and prob<=.05])
    return (pd.DataFrame(rows,columns=["group","tag","panel",*map(str,range(8)),"correct","even","odd","passed"]),
            pd.DataFrame(summary,columns="group center correct ties p consistent passed".split()))


if __name__=="__main__":
    matrix = grams(collect())
    d,s = audit(matrix)
    print(s.to_string(index=False))
    print(d.pivot(index="group",columns=["tag","panel"],values="correct"))
    d.to_csv("docs/49zzfb-scores.csv",index=False)
    s.to_csv("docs/49zzfb-summary.csv",index=False)
    np.savez_compressed("docs/49zzfb-replay.npz",matrix=matrix)
