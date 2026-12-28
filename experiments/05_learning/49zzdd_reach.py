"""Positive reachability without a fixed path length."""
from importlib import import_module
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order


def collect():
    roots,u,v,w,_,_ = import_module("49zzbl_lb4b").graph()
    bp = import_module("49zzbp_specificity")
    cb = np.searchsorted(roots,bp.cb)
    pam = pd.read_csv("docs/49zzbp-pam.csv").drop_duplicates("root")
    pi = np.searchsorted(roots,pam.root)
    ban = np.r_[pi,cb,*[np.searchsorted(roots,bp.bn.subtype_roots(k)) for k in bp.types]]
    with np.load("results/exp49j.npz") as f:
        mod = f["sources"]
    mask = (w>0)&~np.isin(u,mod)
    active = np.ones(len(roots),bool)
    reliable = active.copy()
    for tag in ["bp","bs"]:
        panels = []
        for panel in bp.types:
            x = []
            for h in range(8):
                with np.load(f"results/exp49zz{tag}_{panel}_{h}.npz") as r:
                    x.append(r["whole"][0].astype(int))
            panels.append(np.stack(x))
        a,b = panels
        z = a-b
        active &= a.sum(0)>0
        reliable &= (z.mean(0)>=1)&((z>0).sum(0)>=7)&((z[::2]>0).sum(0)>=3)&((z[1::2]>0).sum(0)>=3)
    assert (active[reliable]).all()
    ref = pd.read_csv("docs/49zzcv-targets.csv")
    records,summary = [],[]
    for name,allowed in [("reliable",reliable),("active",active),("anatomical",np.ones(len(roots),bool))]:
        internal = allowed.copy()
        internal[ban] = False
        sources = internal.copy()
        sources[cb] = True
        targets = internal.copy()
        targets[pi] = True
        m = mask&sources[u]&targets[v]
        graph = csr_matrix((w[m],(u[m],v[m])),shape=(len(roots),len(roots)))
        for origin,start in zip(["left","right"],cb):
            if name=="reliable":
                direct = graph[start].indices
                assert set(roots[direct])==set(ref[(ref.origin==origin)&ref.pass_both].target)
            order,pred = breadth_first_order(graph,start,directed=True)
            count = internal[order].sum()
            for end,side in zip(pi,pam.side):
                if pred[end]<0:
                    continue
                path = [end]
                while path[-1]!=start:
                    path.append(pred[path[-1]])
                path.reverse()
                assert len(path)==len(set(path)) and internal[path[1:-1]].all()
                assert all(graph[a,b]>0 for a,b in zip(path,path[1:]))
                records.append([name,origin,side,roots[end],active[end],reliable[end],len(path)-1,
                                " ".join(map(str,roots[path]))])
            summary.append([name,origin,count])
    return pd.DataFrame(records,columns="mode origin side endpoint active reliable hops path".split()),pd.DataFrame(
        summary,columns="mode origin intermediates".split())


if __name__=="__main__":
    d,s = collect()
    print(s)
    print(d.groupby(["mode","origin","side"]).agg(n=("endpoint","size"),active=("active","sum"),
                                                    reliable=("reliable","sum"),shortest=("hops","min")))
    d.to_csv("docs/49zzdd-paths.csv",index=False)
    s.to_csv("docs/49zzdd-counts.csv",index=False)
