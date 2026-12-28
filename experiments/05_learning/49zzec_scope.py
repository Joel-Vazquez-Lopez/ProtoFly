"""Reaudit fixed-edge analyses under the true KC to MBON mask."""
from importlib import import_module
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

eb = import_module("49zzeb_fixed")
du = import_module("49zzdu_latecore")
dp = import_module("49zzdp_core")


def read(key):
    return pd.read_csv("docs/49zz"+key+".csv")


def component(mat,counts,targets):
    avg = counts.reshape(2,8,-1).mean(1)
    totals = (mat@avg.T).T
    active = counts[:8]>0
    keep = (active.sum(0)>=7)&(active[::2].sum(0)>=3)&(active[1::2].sum(0)>=3)&(totals[0]>0)
    while True:
        new = keep&((mat@(avg[0]*keep))>=.5*totals[0])
        if np.array_equal(new,keep):
            break
        keep = new
    labels = np.full(len(keep),-1)
    _,labels[keep] = connected_components(mat[keep][:,keep],directed=True,connection="strong")
    assert keep[targets].all() and len(set(labels[targets]))==1
    group = labels==labels[targets[0]]
    shares = (mat[targets]@(avg*group).T).T/totals[:,targets]
    return group,shares


def recurrent(roots,u,v,w,mb,ann):
    targets = np.searchsorted(roots,dp.up.dn.targets()[:4])
    pre = dp.up.recordings(roots)
    with np.load("docs/49zzdu-replay.npz") as f:
        late = np.zeros_like(pre)
        late[:,np.searchsorted(roots,f["roots"])] = f["counts"]
    first = np.isin(v,targets)
    print("extra into leaders",np.sum(first&np.isin(u,mb)))
    added = first&np.isin(u,mb)
    extra = pd.DataFrame(dict(root=roots[v[added]],source=roots[u[added]],weight=w[added],
        cell=ann.cell_type.iloc[u[added]].to_numpy(),side=ann.side.iloc[u[added]].to_numpy(),
        back=[((u==i)&(v==j)&(w>0)).any() for i,j in zip(v[added],u[added])]))
    for j in range(16):
        extra[f"n{j}"] = pre[j,u[added]]
    extra.to_csv("docs/49zzec-leader-extra.csv",index=False)
    leaders = dp.up.audit(pd.concat([read("do-inputs"),extra],ignore_index=True))
    leaders.to_csv("docs/49zzec-leaders.csv",index=False)
    print("ranking change",sum(leaders.source!=read("do-summary").source))
    rows = []
    _,raw_u,raw_v,raw_w,_,_ = import_module("49zzbl_lb4b").graph()
    for tag,counts in [("dp",pre),("du",late)]:
        old = read(tag+"-members")
        if tag=="du":
            old = old[old.cutoff==.5]
        for mode in ["restricted","fixed"]:
            m = (w>0)&(u!=v)
            if mode=="restricted":
                src,dst,weights = raw_u,raw_v,raw_w
                m = (weights>0)&(src!=dst)&~np.isin(src,mb)
            else:
                src,dst,weights = u,v,w
            mat = csr_matrix((weights[m],(dst[m],src[m])),shape=(len(roots),len(roots)))
            group,shares = component(mat,counts,targets)
            current = set(roots[group])
            oldset = set(old.root)
            if mode=="restricted":
                assert current==oldset
            print(tag,mode,len(current),len(current-oldset),len(oldset-current),shares.min())
            rows.extend([[tag,mode,r,*shares[:,j],len(current),len(current-oldset),len(oldset-current)]
                         for j,r in enumerate(roots[targets])])
            if tag=="du" and mode=="fixed":
                cut = first&(w>0)&(u!=v)&group[u]
                live = set(zip(roots[u[cut]],roots[v[cut]],w[cut]))
                original = set(map(tuple,read("dv-edges").to_numpy()))
                print("added edges",live-original)
                pd.DataFrame(sorted(live),columns=["source","target","weight"]).to_csv("docs/49zzec-edges.csv",index=False)
                pd.DataFrame(dict(root=sorted(current))).to_csv("docs/49zzec-members.csv",index=False)
                print("cut",len(live),len(live-original),len(original-live))
    return pd.DataFrame(rows,columns="experiment mode root bp bs size added removed".split())


def run():
    roots,u,v,w,ann,mb = eb.graph()
    x = eb.dx.counts(roots)
    pam = read("bp-pam").drop_duplicates("root")
    pi = np.searchsorted(roots,pam.root)
    cb = np.searchsorted(roots,dp.up.dn.di.CB)
    old = ~np.isin(u,mb)
    print("overlap",np.intersect1d(mb,pi))
    print("CB0631 additional",np.sum(~old&(roots[v]==720575940638663221)))
    edges = read("eb-edges")
    added = edges[edges.source.isin(roots[mb])]
    print("added",len(added),added.target.nunique())
    subset = read("eb-added")
    ranks = read("dl-ranks")
    with np.load("docs/49zzeb-extra.npz") as f:
        for i,row in enumerate(subset.itertuples()):
            change = -row.weight*f["x"][...,np.searchsorted(f["ids"],row.source),:].sum(-1).mean((2,3))
            for k,tag in enumerate(["bp","bs"]):
                for j,run in enumerate(["dh","dj"]):
                    ranks.loc[(ranks.root==row.target)&(ranks.tag==tag)&(ranks.run==run),"negative"] += change[k,j]
    ranks.to_csv("docs/49zzec-ranks.csv",index=False)
    fields = []
    a = np.isin(v,pi)
    for mode,mask in [("restricted",a&old),("fixed",a)]:
        pre,post,weight = u[mask],v[mask],w[mask]
        for k,tag in enumerate(["bp","bs"]):
            for j,panel in enumerate(["LB3c","LB3d"]):
                for h in range(8):
                    drive = x[k,0,j,h,pre]*weight
                    g = pam[["root","cell","side"]].copy()
                    g["tag"],g["panel"],g["history"],g["mode"] = tag,panel,h,mode
                    g["spikes"] = x[k,0,j,h,pi]
                    for name,val in [("net",drive),("positive",drive.clip(min=0)),("negative",drive.clip(max=0)),
                                     ("cb",drive*np.isin(pre,cb))]:
                        g[name] = np.bincount(post,weights=val,minlength=len(roots))[pi]
                    fields.append(g)
    d = pd.concat(fields,ignore_index=True)
    change = d[d["mode"]=="fixed"].net.to_numpy()-d[d["mode"]=="restricted"].net.to_numpy()
    print("changed histories, roots",np.count_nonzero(change),pam.root[(change.reshape(-1,len(pam))!=0).any(0)].size)
    ref = read("df-inputs")
    keys = ["tag","panel","history","root"]
    d.to_csv("docs/49zzec-drive.csv",index=False)
    for mode,g in d.groupby("mode"):
        cu = import_module("49zzcu_drive").audit(g[g.cell.isin(["PAM05","PAM06","PAM08"])])
        df = ref.copy()
        df["total"] = g.set_index(keys).loc[pd.MultiIndex.from_frame(df[keys]),"net"].to_numpy()
        if mode=="restricted":
            np.testing.assert_array_equal(df.total,ref.total)
            pd.testing.assert_frame_equal(cu,read("cu-summary"))
        print(mode,"CU",cu.passed.sum(),"DF changed",sum(df.total!=ref.total))
        results = import_module("49zzdf_endpoints").audit(df)
        print(results[results.component=="total"].groupby("root").passed.all())
        if mode=="fixed":
            cu.to_csv("docs/49zzec-types.csv",index=False)
            results.to_csv("docs/49zzec-terminals.csv",index=False)
    direct = read("cv-targets")
    reliable = direct[direct.pass_both&(direct.weight>0)]
    ban = np.r_[pi,cb,*[np.searchsorted(roots,import_module("49zzbn_balanced").subtype_roots(t)) for t in eb.dx.dk.PANELS]]
    for mode,m in [("restricted",old&(w>0)),("fixed",w>0)]:
        last = m&a
        mid = m&np.isin(roots[u],reliable.target)&~np.isin(v,ban)&(u!=v)
        paths = reliable.merge(pd.DataFrame(dict(target=roots[u[mid]],relay=roots[v[mid]])),on="target").merge(
             pd.DataFrame(dict(relay=roots[u[last]],pam_end=roots[v[last]])),on="relay")
        route = direct[direct.target.isin(roots[u[last]])&(direct.weight>0)&direct.eligible]
        print(mode,"CV",route.target.unique(),"DC",len(paths),paths.relay.unique())
    de = import_module("49zzde_signed")
    nodes = read("de-nodes")
    bp = x[:,0].reshape(32,len(roots))
    signs = de.classify(pd.DataFrame(bp.T,columns=nodes.columns[5:]))
    start = signs!=0
    start[ban] = False
    end = start.copy()
    start[cb] = True
    end[pi] = True
    keep = start[u]&end[v]
    ed = pd.DataFrame(dict(source=roots[u[keep]],target=roots[v[keep]],weight=w[keep]))
    idx = np.flatnonzero(start|end)
    n = pd.DataFrame(dict(root=roots[idx],side=ann.side.iloc[idx].to_numpy(),pam=np.isin(idx,pi),
                          detector=np.isin(idx,cb),sign=signs[idx]))
    for key,col in zip(nodes.columns[5:],bp):
        n[key] = col[idx]
    summary,paths = de.audit(n,ed)
    print(summary)
    print("signed same endpoints",set(paths.endpoint)==set(read("de-paths").endpoint))
    summary.to_csv("docs/49zzec-reach.csv",index=False)
    return recurrent(roots,u,v,w,mb,ann)


if __name__=="__main__":
    run().to_csv("docs/49zzec-components.csv",index=False)
