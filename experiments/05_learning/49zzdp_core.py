"""Find positive recurrent components among active approach neurons."""
from importlib import import_module
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

up = import_module("49zzdo_upstream")


def stimulated(roots):
    from protofly.connectome.known_neurons import antennal_orco_root_ids
    a = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                    sep="\t",low_memory=False,usecols=["root_id","cell_type","cell_class","super_class","nerve","side"])
    common = antennal_orco_root_ids(a,substrate_root_ids=roots)
    types = a.set_index("root_id").cell_type
    ids = [r for s in ["left","right"] for r in common[s] if types[r] not in ["ORN_DM1","ORN_DM4"]]
    assert len(ids)==1421
    sel = a[(a.super_class=="sensory")&(a.cell_class=="olfactory")&a.side.isin(["left","right"])&a.root_id.isin(roots)]
    for label in ["ORN_DM1","ORN_DM4"]:
        ids.extend(sorted(sel[sel.cell_type==label].root_id)[:38])
    assert len(set(ids))==1497
    return np.isin(roots,ids)


def collect():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    counts = up.recordings(roots)
    stim = stimulated(roots)
    with np.load("results/exp49j.npz") as f:
        mask = (w>0)&~np.isin(u,f["sources"])&(u!=v)
    pre,post,weight = u[mask],v[mask],w[mask]
    avg = counts.reshape(2,8,-1).mean(1)
    mat = csr_matrix((weight,(post,pre)),shape=(len(roots),len(roots)))
    totals = (mat@avg.T).T
    active = counts.reshape(2,8,-1)>0
    reliable = (active.sum(1)>=7)&(active[:,::2].sum(1)>=3)&(active[:,1::2].sum(1)>=3)
    keep = reliable[0]&(totals[0]>0)
    sizes = [int(keep.sum())]
    while True:
        new = keep&((mat@(avg[0]*keep))>=.5*totals[0])
        if np.array_equal(new,keep):
            break
        keep = new
        sizes.append(int(keep.sum()))
    print("sizes",sizes)
    labels = np.full(len(roots),-1)
    if keep.any():
        _,labels[keep] = connected_components(mat[keep][:,keep],directed=True,connection="strong")
    targets = np.searchsorted(roots,up.dn.targets()[:4])
    rows = []
    for j in targets:
        group = (labels==labels[j])&keep
        for k,tag in enumerate(["bp","bs"]):
            incoming = (mat.getrow(j)@(avg[k]*group))[0]
            rows.append([roots[j],tag,labels[j],group.sum(),stim[group].sum(),reliable[k,j],
                         totals[k,j],incoming,incoming/totals[k,j]])
    selected = keep&np.isin(labels,labels[targets])
    members = pd.DataFrame(dict(root=roots[selected],component=labels[selected],stimulated=stim[selected],
                                cell=ann.cell_type.iloc[selected].fillna("untyped").to_numpy()))
    return pd.DataFrame(rows,columns="root tag component size stimulated active total within share".split()),members


def audit(d,m):
    ref = pd.read_csv("docs/49zzdo-summary.csv")
    q = d.merge(ref[ref["rank"]==1],on=["root","tag"],validate="1:1")
    assert len(q)==8
    np.testing.assert_allclose(q.total,q.positive,rtol=0,atol=1e-8)
    np.testing.assert_allclose(d.within/d.total,d.share)
    for r in d.itertuples():
        g = m[m.component==r.component]
        assert len(g)==r.size and g.stimulated.sum()==r.stimulated
        assert (r.root in set(g.root))==(r.component>=0)
    return d.component.nunique()==1 and d["size"].min()>1 and d.active.all() and d.share.min()>=.5


if __name__=="__main__":
    d,m = collect()
    print(d.to_string(index=False),audit(d,m))
    d.to_csv("docs/49zzdp-summary.csv",index=False)
    m.to_csv("docs/49zzdp-members.csv",index=False)
