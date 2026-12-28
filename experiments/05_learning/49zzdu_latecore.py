"""Recurrent inputs in the last half-second after complete withdrawal."""
from importlib import import_module
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

dr = import_module("49zzdr_refractory")


def collect():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    ids = np.searchsorted(roots,dr.dq.dn.targets())
    groups = {str(roots[i]):np.array([i]) for i in ids}
    groups.update(olfactory=np.flatnonzero(dr.dq.dp.stimulated(roots)),
                  component=np.flatnonzero(np.isin(roots,pd.read_csv("docs/49zzdp-members.csv").root)),
                  leaders=ids[:4],pam=ids[4:12],cb=ids[12:],bpn=dr.bpn_ids(roots),brain=np.arange(len(roots)))
    ref = pd.read_csv("docs/49zzdt-bins.csv").set_index(["tag","history","group"])
    samples = []
    for tag in ["bp","bs"]:
        for h in range(8):
            with np.load(f"results/exp49zzdt_cold_49zz{tag}_LB3c_{h}.npz") as r:
                x = np.bincount(r["cells"][r["times"]>=25000],minlength=len(roots))
            for key,idx in groups.items():
                assert x[idx].sum()==ref.loc[(tag,h,key),[f"bin{i}" for i in range(25,30)]].sum()
            samples.append(x)
    counts = np.stack(samples)
    with np.load("results/exp49j.npz") as f:
        keep = (w>0)&~np.isin(u,f["sources"])&(u!=v)
    pre,post,weight = u[keep],v[keep],w[keep]
    # Drop only presynaptic sources with zero events in all 16 windows.
    used = counts.sum(0)>0
    used[ids[:4]] = True
    assert not used[np.r_[groups["olfactory"],groups["bpn"]]].any()
    edge = used[pre]&used[post]
    remap = np.cumsum(used)-1
    return dict(roots=roots[used],counts=counts[:,used],pre=remap[pre[edge]],post=remap[post[edge]],
                weight=weight[edge],cell=ann.cell_type.iloc[used].fillna("untyped").to_numpy(dtype=str))


def evaluate(roots,counts,pre,post,weight,cell):
    ids = np.searchsorted(roots,dr.dq.dn.targets()[:4])
    np.testing.assert_array_equal(roots[ids],dr.dq.dn.targets()[:4])
    avg = counts.reshape(2,8,-1).mean(1)
    mat = csr_matrix((weight,(post,pre)),shape=(len(roots),len(roots)))
    totals = (mat@avg.T).T
    active = counts.reshape(2,8,-1)>0
    reliable = (active.sum(1)>=7)&(active[:,::2].sum(1)>=3)&(active[:,1::2].sum(1)>=3)
    prior = pd.read_csv("docs/49zzdp-members.csv")
    old = np.isin(roots,prior.root)
    rows,parts,ranks = [],[],[]
    for cutoff in [.5,.9]:
        keep = reliable[0]&(totals[0]>0)
        while True:
            new = keep&((mat@(avg[0]*keep))>=cutoff*totals[0])
            if np.array_equal(new,keep):
                break
            keep = new
        labels = np.full(len(roots),-1)
        if keep.any():
            _,labels[keep] = connected_components(mat[keep][:,keep],directed=True,connection="strong")
        for j in ids:
            group = (labels==labels[j])&keep
            for k,tag in enumerate(["bp","bs"]):
                incoming = (mat.getrow(j)@(avg[k]*group))[0]
                rows.append([cutoff,roots[j],tag,labels[j],group.sum(),(group&old).sum(),reliable[k,j],
                             totals[k,j],incoming,incoming/totals[k,j]])
        selected = keep&np.isin(labels,labels[ids])
        parts.append(pd.DataFrame(dict(cutoff=cutoff,root=roots[selected],component=labels[selected],
                                       prior=old[selected],cell=cell[selected])))
    for j in ids:
        m = post==j
        z = pre[m]
        shares = avg[:,z]*weight[m]/totals[:,j,None]
        for rank,i in enumerate(np.lexsort((roots[z],-shares[0])),1):
            ranks.append([roots[j],rank,roots[z[i]],cell[z[i]],weight[m][i],*shares[:,i]])
    return (pd.DataFrame(rows,columns="cutoff root tag component size previous active total within share".split()),
            pd.concat(parts,ignore_index=True),
            pd.DataFrame(ranks,columns="root rank source cell weight bp bs".split()))


if __name__=="__main__":
    data = collect()
    d,m,r = evaluate(**data)
    print(d.to_string(index=False))
    print(r[r["rank"]<=3].to_string(index=False))
    print(len(data["roots"]),len(data["pre"]))
    np.savez_compressed("docs/49zzdu-replay.npz",**data)
    for k,g in [("summary",d),("members",m),("ranks",r)]:
        g.to_csv(f"docs/49zzdu-{k}.csv",index=False)
