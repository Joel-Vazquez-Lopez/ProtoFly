"""Follow the fixed projection across the last hop before direct PAM afferents."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

er = import_module("49zzer_distance")
STAGES = ["second_positive","second_negative","second_net","all_positive","all_negative","all_net","output"]


def project():
    roots,u,v,w,ann,dist = er.graph()
    n = pd.read_csv("docs/49zzeb-nodes.csv")
    direct = np.flatnonzero((dist==1)&~np.isin(roots,n[n.mb].root))
    mask = np.isin(v,direct)
    pre,post,weights = u[mask],np.searchsorted(direct,v[mask]),w[mask].astype(np.int64)
    assert np.array_equal(w[mask],weights)
    second = (dist==2)&~np.isin(roots,er.eq.ep.CB)
    matrices = []
    for group in [second[pre],np.ones(len(pre),bool)]:
        for sign in [1,-1]:
            m = group&(weights*sign>0)
            matrices.append(csr_matrix((weights[m],(post[m],pre[m])),shape=(len(direct),len(roots))))
    with np.load("docs/49zzeb-replay.npz") as f:
        ref = f["net"]
    j = pd.Index(n[n.mid].root).get_indexer(roots[direct])
    assert (j>=0).all()
    total = matrices[2]+matrices[3]
    for ix,c,t in er.eb.dx.dk.recordings():
        late = np.bincount(c[t>=1000],minlength=len(roots))
        np.testing.assert_array_equal(total@late,ref[ix][j])
    diff,active,_ = er.counts(roots)
    projected = [np.stack([mat@sample for sample in diff]) for mat in matrices]
    a,b,c,d = projected
    return roots[direct],active[direct],[a,b,a+b,c,d,c+d,diff[:,direct]]


def collect():
    ids,active,x = project()
    return dict(ids=ids,active=active,matrices=np.stack([er.gram(y[:,m]) for y in x
                for m in [np.ones(len(ids),bool),active,~active]]))


def audit(ids,active,matrices):
    assert len(np.unique(ids))==len(ids) and matrices.shape==(21,32,32)
    rows,perms = [],[]
    for i,stage in enumerate(STAGES):
        full,yes,no = matrices[i*3:i*3+3]
        np.testing.assert_array_equal(full,yes+no)
        for group,n,g in [("all",len(ids),full),("active",active.sum(),yes),("silent",(~active).sum(),no)]:
            scores,passes,p = er.score(g)
            rows.append([stage,group,n,*(scores>0).sum(-1).ravel(),passes.sum(),p[0]])
            perms.append(p)
    d = pd.DataFrame(rows,columns="stage group n bp_dh bp_dj bs_dh bs_dj sets cosine".split())
    maximum = np.max(perms,axis=0)
    d["adjusted_p"] = (maximum[None,:]>=d.cosine.to_numpy()[:,None]-1e-12).mean(1)
    d["passed"] = (d.sets==4)&(d.adjusted_p<=.05)
    return d


if __name__=="__main__":
    data = collect()
    d = audit(**data)
    print(d.to_string(index=False))
    d.to_csv("docs/49zzet-summary.csv",index=False)
    np.savez_compressed("docs/49zzet-replay.npz",**data)
