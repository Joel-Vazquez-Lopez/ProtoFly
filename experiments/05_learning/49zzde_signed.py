"""Signed paths through replicated increases and decreases."""
from importlib import import_module
from collections import deque
import numpy as np
import pandas as pd


def collect():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    bp = import_module("49zzbp_specificity")
    cb = np.searchsorted(roots,bp.cb)
    pam = pd.read_csv("docs/49zzbp-pam.csv").drop_duplicates("root")
    pi = np.searchsorted(roots,pam.root)
    ban = np.r_[pi,cb,*[np.searchsorted(roots,bp.bn.subtype_roots(k)) for k in bp.types]]
    sign = np.zeros(len(roots),int)
    counts = {}
    for tag in ["bp","bs"]:
        for panel in bp.types:
            for h in range(8):
                with np.load(f"results/exp49zz{tag}_{panel}_{h}.npz") as r:
                    counts[f"{tag}_{panel}_{h}"] = r["whole"][0].astype(int)
    sign[:] = classify(pd.DataFrame(counts))
    assert (sign[cb]==1).all()
    internal = sign!=0
    internal[ban] = False
    sources = internal.copy()
    sources[cb] = True
    targets = internal.copy()
    targets[pi] = True
    with np.load("results/exp49j.npz") as f:
        sources[f["sources"]] = False
    eligible = sources[u]&targets[v]&(w!=0)
    edges = pd.DataFrame(dict(source=roots[u[eligible]],target=roots[v[eligible]],weight=w[eligible]))
    nodes = np.flatnonzero(sources|targets)
    d = pd.DataFrame(dict(root=roots[nodes],side=ann.side.iloc[nodes].to_numpy(),
                          pam=np.isin(nodes,pi),detector=np.isin(nodes,cb),sign=sign[nodes]))
    for k,x in counts.items():
        d[k] = x[nodes]
    return d,edges


def classify(d):
    sign = np.zeros(len(d),int)
    for direction in [1,-1]:
        valid = np.ones(len(d),bool)
        for tag in ["bp","bs"]:
            a,b = [d[[f"{tag}_{panel}_{h}" for h in range(8)]].to_numpy() for panel in ["LB3c","LB3d"]]
            z = direction*(a-b)
            valid &= (z.mean(1)>=1)&((z>0).sum(1)>=7)&((z[:,::2]>0).sum(1)>=3)&((z[:,1::2]>0).sum(1)>=3)
        sign[valid] = direction
    return sign


def audit(d,edges):
    np.testing.assert_array_equal(classify(d),d.sign)
    assert d.root.is_unique and d.pam.sum()==307 and d.detector.sum()==2
    sign = d.set_index("root").sign.to_dict()
    side = d.set_index("root").side.to_dict()
    pam = set(d[d.pam].root)
    ref = pd.read_csv("docs/49zzdd-counts.csv").query("mode=='reliable'").set_index("origin")
    rows,paths = [],[]
    for positive in [True,False]:
        adj = {}
        for edge in edges.itertuples():
            if positive and edge.weight<0:
                continue
            predicted = sign[edge.source]*int(np.sign(edge.weight))
            if edge.target in pam or sign[edge.target]==predicted:
                adj.setdefault(edge.source,[]).append((edge.target,predicted))
        for start in d[d.detector].root:
            q = deque([start])
            seen = {start:(start,)}
            ends = {}
            while q:
                i = q.popleft()
                for j,pred in adj.get(i,[]):
                    if j in pam:
                        ends.setdefault((j,pred),seen[i]+(j,))
                    elif j not in seen:
                        seen[j] = seen[i]+(j,)
                        q.append(j)
            if positive:
                assert not ends and len(seen)-1==ref.loc[side[start],"intermediates"]
                continue
            for direction in [1,-1]:
                n = sum(sign[i]==direction for i in seen if i!=start)
                rows.append([side[start],direction,n,*[sum(s==direction and side[j]==hemi for j,s in ends)
                                                       for hemi in ["left","right"]]])
            for (j,pred),path in ends.items():
                paths.append([side[start],j,side[j],pred,sign[j],pred==sign[j]," ".join(map(str,path))])
    return (pd.DataFrame(rows,columns="origin direction intermediates left right".split()),
            pd.DataFrame(paths,columns="origin endpoint side predicted observed passed path".split()))


if __name__=="__main__":
    d,e = collect()
    s,p = audit(d,e)
    print(s.to_string(index=False),len(p),p.endpoint.nunique(),p.passed.sum())
    print(p.head(4).to_string(index=False))
    for k,g in [("nodes",d),("edges",e),("summary",s),("paths",p)]:
        g.to_csv(f"docs/49zzde-{k}.csv",index=False)
