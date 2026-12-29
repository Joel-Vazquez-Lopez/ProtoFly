"""One-second count and spacing bounds for positive arrivals to PAM."""
from importlib import import_module

import numpy as np
import pandas as pd

hg = import_module("49zzhg_convergence")
ha = import_module("49zzha_partners")


def audit():
    e = hg.read("ha-edges")
    posts = ha.targets()
    ids = np.union1d(e.source,posts)
    with np.load("docs/49zzha-replay.npz") as f:
        x = f["counts"]
    pam,_,_ = ha.gz.gy.fs.ei.layout()
    with np.load("docs/49zzfs-metrics.npz") as f:
        peaks = f["peak"][:,pd.Index(pam.root).get_indexer(posts)]
    kernel = hg.hd.filter_kicks(np.r_[.275,np.zeros(9999)])
    blocks = sorted([kernel[i:i+22].max() for i in range(0,len(kernel),22)],reverse=True)
    capacity = np.r_[0,np.cumsum(blocks)]
    links = hg.read("hg-summary").set_index("pam")
    pos = hg.read("hd-contacts").panel.str.endswith("_c").to_numpy()
    rows,contacts,candidates = [],[],[]
    for i,root in enumerate(posts):
        q = e[(e.target==root)&(e.weight>0)]
        counts = x[:,np.searchsorted(ids,q.source)]
        w = q.weight.to_numpy()
        active = counts.any(0)
        bound = capacity[counts]@w
        peak = peaks[:,i]
        assert (peak<=bound+1e-8).all()
        route = links.loc[root,"bound"]
        if route:
            source = hg.hd.ROOT if root==hg.hf.PAM else hg.RELAY
            assert not counts[:,q.source==source].any() and (q.source==source).sum()==1
        eligible = bound>7
        possible = ha.gz.gy.fs.reliable(eligible[pos].reshape(6,8))
        route_peak = peak+route
        edge_count = 0
        for r in q[~active].itertuples():
            if route and r.source==source:
                continue
            ceiling = route_peak.max()+capacity[-1]*r.weight
            if ceiling>7:
                candidates.append([root,r.source,r.cell,r.side,r.weight,ceiling])
                edge_count += 1
        rows.append([root,len(q),active.sum(),peak.max(),7-peak.max(),bound.max(),eligible[pos].sum(),
                     eligible[~pos].sum(),possible,w[active].sum()*capacity[-1],w.sum()*capacity[-1],
                     route,route_peak.max(),edge_count])
        contacts.extend([root,j,pos[j],peak[j],bound[j],route_peak[j]] for j in range(len(x)))
    return (pd.DataFrame(rows,columns="pam positive active peak gap budget_max hits controls possible active_bound wired_bound route combined candidates".split()),
            pd.DataFrame(contacts,columns="pam trial reward peak budget combined".split()),
            pd.DataFrame(candidates,columns="pam source cell side weight ceiling".split()))


if __name__=="__main__":
    s,d,c = audit()
    print(s.round(3).to_string(index=False))
    for k,q in zip(["summary","contacts","candidates"],[s,d,c]):
        q.to_csv("docs/49zzhh-"+k+".csv",index=False)
