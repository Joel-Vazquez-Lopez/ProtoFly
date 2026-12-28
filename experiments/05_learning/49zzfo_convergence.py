"""Fixed incoming drive at four silent relays."""
from importlib import import_module

import numpy as np
import pandas as pd

fn = import_module("49zzfn_signed")
TARGETS = {720575940638663221:1,720575940623847181:-1,720575940634260636:1,720575940637647950:-1}


def collect():
    roots,u,v,w,ann,mb = fn.fm.eb.graph()
    targets = np.searchsorted(roots,list(TARGETS))
    assert not np.isin(targets,mb).any() and list(roots[targets])==list(TARGETS)
    m = np.isin(v,targets)
    e = pd.DataFrame(dict(source=roots[u[m]],target=roots[v[m]],weight=w[m]))
    ids = np.unique(np.r_[targets,u[m]])
    n = pd.DataFrame(dict(root=roots[ids],cell=ann.cell_type.iloc[ids].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[ids].fillna("untyped").to_numpy()))
    counts = np.zeros((64,3,len(ids)),int)
    for ix,c,t in fn.fj.recordings():
        k = np.ravel_multi_index(ix,(16,2,2))
        for j,end in enumerate([982,9982,10000]):
            counts[k,j] = np.bincount(c[t<end],minlength=len(roots))[ids]
    return n,e,dict(counts=counts)


def audit(n,e,counts):
    pos = pd.Index(n.root)
    assert counts.shape==(64,3,len(n)) and (np.diff(counts,axis=1)>=0).all()
    assert not counts[:,2,pos.get_indexer(list(TARGETS))].any()
    with np.load("docs/49zzff-replay.npz") as f:
        np.testing.assert_array_equal(counts[:,2,pos.get_indexer(fn.CB)],f["counts"][:,4:8,3,3:5].reshape(64,2))
    links = pd.read_csv("docs/49zzfn-edges.csv")
    pam = pd.read_csv("docs/49zzbp-pam.csv").root.unique()
    rows,leaders = [],[]
    for target,sign in TARGETS.items():
        out = links[(links.source==target)&links.target.isin(pam)]
        assert len(out) and (out.weight*sign>0).all()
        a = e[e.target==target]
        ids = pos.get_indexer(a.source)
        assert ids.min()>=0 and a.source.is_unique
        w = a.weight.to_numpy()
        left,right = [a.source.to_numpy()==i for i in fn.CB]
        assert list(n.side.iloc[pos.get_indexer(fn.CB)])==["left","right"]
        groups = dict(excitation=w>0,inhibition=w<0,total=w!=0,left=left,right=right,without=~(left|right))
        name = n.cell.iat[pos.get_loc(target)]
        for k,ms in enumerate([100,1000]):
            z = (counts[:,k,ids]*w).reshape(2,8,2,2,-1)
            diff = z[:,:,:,0]-z[:,:,:,1]
            co = diff[0].mean((0,1))
            for direction in [1,-1]:
                i = np.lexsort((a.source.to_numpy(),-direction*co))[0]
                if direction*co[i]<=0:
                    continue
                q = n.iloc[ids[i]]
                leaders.append([name,ms,q.root,q.cell,q.side,w[i],co[i],diff[1,:,:,i].mean(),
                                all(fn.fj.reliable(direction*y) for y in diff[1,:,:,i].T)])
            for group,mask in groups.items():
                y = diff[:,:,:,mask].sum(-1)
                trend = int(fn.gate(y))-int(fn.gate(-y))
                rows.append([name,ms,group,*y.mean(1).ravel(),*(y*sign>0).sum(1).ravel(),trend,trend==sign])
    return (pd.DataFrame(rows,columns="cell ms group co_A co_B cs_A cs_B wins_co_A wins_co_B wins_cs_A wins_cs_B trend passed".split()),
            pd.DataFrame(leaders,columns="target ms root cell side weight co cs transferred".split()))


if __name__=="__main__":
    n,e,data = collect()
    s,l = audit(n,e,**data)
    for name,q in [("nodes",n),("edges",e),("summary",s),("leaders",l)]:
        q.to_csv("docs/49zzfo-"+name+".csv",index=False)
    np.savez_compressed("docs/49zzfo-replay.npz",**data)
    print(s[(s.group=="total")|((s.cell=="CB0631")&(s.ms==1000))].to_string(index=False))
    print(l[l.ms==1000].to_string(index=False))
