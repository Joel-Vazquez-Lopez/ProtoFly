"""Model wiring to the two endpoints of KC to MBON plastic edges."""
import numpy as np
import pandas as pd


def nodes():
    return pd.read_csv("docs/49zzfs-cells.csv"),pd.read_csv("docs/49zzg-cells.csv")


def collect():
    pam,mb = nodes()
    with np.load("results/exp49zy.npz") as f:
        kc = f["ids"]
    with np.load("results/exp49j.npz") as f:
        roots,u,v,w = (f[k] for k in ["roots","pre","post","signed"])
        np.testing.assert_array_equal(roots[f["sources"]],mb.root)
    keep = np.isin(roots[u],kc)&np.isin(roots[v],mb.root)
    plastic = pd.DataFrame(dict(kc=roots[u[keep]],mbon=roots[v[keep]],weight=w[keep]))
    plastic["index"] = pd.Index(kc).get_indexer(plastic.kc)
    targets = np.r_[kc,mb.root]
    m = np.isin(roots[u],pam.root)&np.isin(roots[v],targets)
    model = pd.DataFrame(dict(pam=roots[u[m]],target=roots[v[m]],signed=w[m]))
    chunks = []
    for z in pd.read_csv("data/raw/flywire/connections_princeton.csv.gz",chunksize=250000,
                         usecols=["pre_root_id","post_root_id","syn_count"]):
        chunks.append(z[z.pre_root_id.isin(pam.root)&z.post_root_id.isin(targets)])
    raw = pd.concat(chunks).rename(columns=dict(pre_root_id="pam",post_root_id="target"))
    raw = raw.groupby(["pam","target"],as_index=False).syn_count.sum()
    edges = model.merge(raw,how="outer",validate="one_to_one")
    assert not edges.isna().any().any()
    return plastic,edges


def traces():
    d = pd.read_csv("docs/49zzcs-results.csv")
    with np.load("docs/49zzw-replay.npz") as f:
        center = f["center"]
    with np.load("docs/49zzcs-replay.npz") as f:
        obs,diag,prior,final = (f[k] for k in ["obs","diag","traces","final"])
    assert prior.shape==final.shape==(156,5068)
    signs = []
    for i,r in enumerate(d.itertuples()):
        x = obs[i]-center[diag[i,:,0].astype(int)]
        j = r.first^r.chosen
        v = x[j]-x[1-j]
        sign = 0 if r.contact<0 else (1 if min(r.left,r.right)>=2 else -1)
        expected = prior[i] if not sign else .6*prior[i]+sign*(v/max(1.,np.linalg.norm(v)))
        np.testing.assert_array_equal(expected,final[i])
        signs.append(sign)
    return prior,final,np.array(signs)


def audit(plastic,edges):
    pam,mb = nodes()
    assert len(plastic)==15535 and plastic.kc.nunique()==5068 and (plastic.weight>0).all()
    assert not plastic.duplicated(["kc","mbon"]).any() and set(plastic.mbon)==set(mb.root)
    assert plastic[["kc","index"]].drop_duplicates().shape[0]==5068 and set(plastic["index"])==set(range(5068))
    assert len(pam)==307 and len(mb)==30 and edges.pam.isin(pam.root).all()
    assert ((edges.signed==0)|(edges.signed.abs()==edges.syn_count)).all()
    raw = edges.merge(mb[["root","cell_type"]],left_on="target",right_on="root")
    totals = raw.groupby("cell_type").syn_count.sum().reindex(mb.cell_type.unique(),fill_value=0)
    assert totals.min()>=100
    with np.load("docs/49zzfs-metrics.npz") as f:
        active = pam.root[f["actual"].any(0)]
    rows = []
    for label,q in [("raw",edges),("model",edges[edges.signed!=0]),
                    ("active",edges[(edges.signed!=0)&edges.pam.isin(active)]),
                    ("selective",edges[(edges.signed!=0)&edges.pam.isin(pam.root[pam.fire_selective])])]:
        links = q.groupby("target").pam.apply(set).to_dict()
        for r in mb.itertuples():
            z = plastic[plastic.mbon==r.root]
            a = links.get(r.root,set())
            b = [links.get(k,set()) for k in z.kc]
            rows.append([label,r.root,r.cell_type,r.side,totals[r.cell_type],len(z),len(a),
                         len(z) if a else 0,sum(map(bool,b)),sum(bool(a&x) for x in b),
                         sum(bool(a|x) for x in b)])
    return pd.DataFrame(rows,columns="scope root cell side type_synapses pairs partners mbon kc shared either".split())


if __name__=="__main__":
    plastic,edges = collect()
    d = audit(plastic,edges)
    _,_,signs = traces()
    print(d.groupby(["scope","side"])[["pairs","mbon","kc","shared","either"]].sum())
    print(d.groupby("scope").partners.agg(lambda x:(x>0).sum()))
    print("signs",np.unique(signs,return_counts=True))
    print("sign",np.sign(edges.signed).value_counts())
    for name,q in [("plastic",plastic),("edges",edges),("coverage",d)]:
        q.to_csv("docs/49zzfy-"+name+".csv",index=False)
