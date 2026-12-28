"""Prespecified PAM spike timing contrasts in matched panels."""
import numpy as np
import pandas as pd

TAGS = ["bp","bs"]
PANELS = ["LB3c","LB3d"]


def collect():
    events,counts = [],[]
    for tag in TAGS:
        for panel in PANELS:
            for h in range(8):
                name = f"49zz{tag}_{panel}_{h}"
                with np.load(f"results/exp49zzdh_{name}.npz") as r,np.load(f"results/exp{name}.npz") as original:
                    t,c = r["times"],r["cells"]
                    ids,roots = r["indices"],r["roots"]
                    np.testing.assert_array_equal(ids,original["indices"])
                    np.testing.assert_array_equal(roots,original["roots"])
                    for key,mask in [("early",t<1000),("whole",t>=1000)]:
                        np.testing.assert_array_equal(np.bincount(c[mask],minlength=original[key].shape[1]),
                                                      original[key][0])
                    idx = pd.Index(ids).get_indexer(c)
                    m = idx>=0
                    events.append(pd.DataFrame(dict(tag=tag,panel=panel,history=h,root=roots[idx[m]],tick=t[m])))
                    counts.append(pd.DataFrame(dict(tag=tag,panel=panel,history=h,root=roots,
                                                    early=original["early"][0,ids],late=original["whole"][0,ids])))
    return pd.concat(events,ignore_index=True),pd.concat(counts,ignore_index=True)


def matrices(events,counts):
    cells = pd.read_csv("docs/49zzbp-pam.csv").drop_duplicates("root")
    assert len(cells)==307 and cells.side.isin(["left","right"]).all()
    shape = (2,2,8,307)
    idx = tuple(pd.Index(values).get_indexer(events[key]) for key,values in
                zip(["tag","panel","history","root"],[TAGS,PANELS,range(8),cells.root]))
    assert all((i>=0).all() for i in idx) and events.tick.between(0,9999).all()
    assert not events.duplicated().any()
    bins = np.zeros((*shape,10),int)
    np.add.at(bins,(*idx,events.tick.to_numpy()//1000),1)
    first = np.full(shape,2000)
    np.minimum.at(first,idx,events.tick.to_numpy())
    ref = pd.MultiIndex.from_product([TAGS,PANELS,range(8),cells.root],names=["tag","panel","history","root"])
    g = counts.set_index(ref.names)
    assert len(g)==len(ref) and g.index.is_unique
    np.testing.assert_array_equal(g.loc[ref,"early"].to_numpy(),bins[...,0].ravel())
    np.testing.assert_array_equal(g.loc[ref,"late"].to_numpy(),bins[...,1:].sum(-1).ravel())
    for i,tag in enumerate(TAGS):
        p = pd.read_csv(f"docs/49zz{tag}-pam.csv")
        keys = ["panel","history","root"]
        pd.testing.assert_series_equal(p.set_index(keys).spikes.sort_index(),g.loc[tag].late.sort_index(),
                                       check_names=False)
        q = pd.read_csv(f"docs/49zz{tag}-contacts.csv").set_index(keys[:2]).sort_index()
        np.testing.assert_array_equal(q.early,bins[i,...,0].sum(-1).ravel())
    return cells,bins,first


def evaluate(events,counts):
    cells,bins,first = matrices(events,counts)
    active = bins.sum((0,1,2,4))>0
    groups = {"all":np.ones(len(cells),bool)}
    for key in ["side","cell","root"]:
        for label in cells.loc[active,key].unique():
            groups[str(label)] = cells[key].eq(label).to_numpy()
    rows = []
    for group,mask in groups.items():
        b = bins[:,:,:,mask,:].sum(3)
        f = first[:,:,:,mask].min(3)/10
        for j in range(11):
            x = b[...,j] if j<10 else -f
            for sign in [1,-1]:
                v = sign*(x[:,0]-x[:,1])
                ok = v>0
                row = [group,j*100 if j<10 else -1,sign]
                for i in range(2):
                    even,odd = ok[i,::2].sum(),ok[i,1::2].sum()
                    passed = v[i].mean()>=(1 if j<10 else 10) and even+odd>=7 and min(even,odd)>=3
                    row.extend([v[i].mean(),even,odd,(v[i]==0).sum(),passed])
                rows.append(row)
    cols = ["group","start","direction"]+[f"{tag}_{k}" for tag in TAGS for k in ["gain","even","odd","ties","pass"]]
    return pd.DataFrame(rows,columns=cols)


if __name__=="__main__":
    events,counts = collect()
    d = evaluate(events,counts)
    print("spikes",len(events),"groups",d.group.unique())
    print(d[d.bp_pass|d.bs_pass].to_string(index=False))
    print("replicated",(d.bp_pass&d.bs_pass).sum())
    for name,g in [("events",events),("counts",counts),("summary",d)]:
        g.to_csv(f"docs/49zzdh-{name}.csv",index=False)
