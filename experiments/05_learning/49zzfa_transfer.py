"""Held-out transfer using archived co and cs fork approaches."""
from importlib import import_module
from pathlib import Path

import numpy as np
import pandas as pd


def simulate(brain,roots,edges,trial,outcome,two):
    from brian2 import ms
    tag = "cs" if two else "co"
    rows = pd.read_csv(f"docs/49zz{tag}-results.csv",float_precision="round_trip")
    edges.use_reference = True
    for h in range(8):
        dest = Path(f"results/exp49zzfa_{tag}_{h}.npz")
        if dest.exists():
            continue
        data = {}
        group = rows[rows.history==h]
        pair = group[(group.offset==0)&group.arm.isin(["move","stay"])]
        assert sorted(pair.stimulus)==[1,2] and pair.seed.nunique()==1
        with np.load(f"results/exp49zz{tag}_{h}.npz") as r:
            for i,row in enumerate(pair.itertuples()):
                t = group.index.get_loc(row.Index)
                edges.trace = r["traces"][t].copy()
                edges.log.clear()
                edges.whole.clear()
                chosen,vector,scores,obs,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
                np.testing.assert_array_equal(obs,r["obs"][t])
                np.testing.assert_allclose(scores,[row.first_score,row.second_score],rtol=0,atol=1e-7)
                p = r["paths"]
                np.testing.assert_allclose(path,p[p[:,0]==row.Index,2:],rtol=0,atol=1e-7)
                assert chosen==row.chosen
                start = len(brain.mon.i)
                end = float(brain.net.t/ms)
                if i==0:
                    before = np.asarray(brain.mon.i[:]).copy(),np.asarray(brain.mon.t[:]/ms).copy()
                    trace = edges.trace.copy()
                else:
                    np.testing.assert_array_equal(edges.trace,trace)
                    np.testing.assert_array_equal(brain.mon.i[:],before[0])
                    np.testing.assert_array_equal(brain.mon.t[:]/ms,before[1])
                result = outcome(pose,goals,vector,row.sugar,False)
                np.testing.assert_array_equal(result,[row.contact,row.mn9,row.left,row.right,row.stimulus,row.drive,row.off_drive])
                panel = "LB3c" if row.stimulus==1 else "LB3d"
                cells = np.asarray(brain.mon.i[start:]).copy()
                ticks = np.rint((np.asarray(brain.mon.t[start:]/ms)-end)*10).astype(int)
                assert len(cells)==len(ticks) and ticks.min()>=0 and ticks.max()<10000
                data[panel+"_cells"],data[panel+"_ticks"] = cells,ticks
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,**data)
        tmp.replace(dest)
        print(tag,h,"verified",flush=True)


def collect():
    ex = import_module("49zzex_gng")
    er = ex.et.er
    roots,_,_,_,_,dist = er.graph()
    cb = np.isin(roots,er.eq.ep.CB)
    train,_,_ = er.counts(roots)
    targets,_,regional,_,g = ex.regional()
    leaders = pd.read_csv("docs/49zzex-edges.csv")
    direct = dist==1
    second = (dist==2)&~cb
    with np.load("docs/49zzer-replay.npz") as f:
        np.testing.assert_array_equal(er.gram(train[:,direct]),f["matrices"][1])
        np.testing.assert_array_equal(er.gram(train[:,second]),f["matrices"][3])
        np.testing.assert_array_equal(er.gram(train[:,cb]),f["control"])
    from scipy.sparse import csr_matrix
    u,v = np.searchsorted(roots,g.source),pd.Index(targets).get_indexer(g.target)
    assert second[u].all() and (v>=0).all()
    projection = csr_matrix((g.signed.to_numpy(),(v,u)),shape=(len(targets),len(roots)))
    def features(x):
        part = np.stack([projection@y for y in x])
        return [x[:,second],x[:,direct],part,part[:,targets==ex.LEADER],
                x[:,np.searchsorted(roots,targets)],x[:,cb]]
    training = features(train)
    np.testing.assert_array_equal(training[2],regional)
    contacts,held = [],[]
    for tag in ["co","cs"]:
        ref = pd.read_csv(f"docs/49zz{tag}-results.csv")
        for h in range(8):
            pair = np.zeros((len(roots),10),int)
            with np.load(f"results/exp49zzfa_{tag}_{h}.npz") as r:
                for p,panel in enumerate(["LB3c","LB3d"]):
                    c,t = r[panel+"_cells"],r[panel+"_ticks"]
                    counts = np.bincount(c[t>=1000],minlength=len(roots))
                    ids = import_module("49zzbn_balanced").subtype_roots(panel)
                    sensor = counts[np.searchsorted(roots,ids)]
                    left,right = counts[np.searchsorted(roots,er.eq.ep.CB)]
                    row = ref[(ref.history==h)&(ref.offset==0)&(ref.stimulus==p+1)]
                    assert len(row)==1 and row.initial.iloc[0]==h%2
                    np.testing.assert_array_equal([left,right],row[["left","right"]].to_numpy()[0])
                    drives = counts[np.searchsorted(roots,leaders.source)]@leaders[["gng","weight"]].to_numpy()
                    contacts.append([tag,h,panel,row.seed.iloc[0],sensor.min(),sensor.sum(),left,right,
                                     sum(c==np.searchsorted(roots,ex.LEADER)),*drives])
                    m = t<9982
                    np.add.at(pair,(c[m],(t[m]+18)//1000),1-2*p)
            held.append(pair)
    testing = features(np.stack(held))
    grams = np.stack([er.gram(np.concatenate([a.reshape(2,2,8,-1)[:,0].reshape(16,-1),b.reshape(16,-1)]))
                      for a,b in zip(training,testing)])
    return pd.DataFrame(contacts,columns="tag history panel seed minimum sensory left right spikes gng total".split()),grams


def audit(contacts,grams):
    assert grams.shape==(6,32,32) and np.array_equal(grams,grams.transpose(0,2,1))
    assert len(contacts)==32 and contacts.seed.nunique()==16 and contacts.minimum.min()>0
    assert (contacts.groupby(["tag","history"]).sensory.nunique()==1).all()
    np.testing.assert_array_equal(contacts[["left","right"]].min(axis=1)>=2,contacts.panel=="LB3c")
    names = ["distance_two","direct","GNG","LAL119","output","CB0573"]
    scores = grams[:,16:,:16].mean(2)
    signs = 1.-2*((np.arange(65536)[:,None]>>np.arange(16))&1)
    norm = np.linalg.norm(scores,axis=1)
    perm = np.divide(signs@scores.T,norm,out=np.zeros((65536,6)),where=norm>0)
    maximum = perm[:,:5].max(1)
    rows,summary = [],[]
    for j,key in enumerate(names):
        both = True
        for tag,x in zip(["co","cs"],scores[j].reshape(2,8)):
            ok = x>0
            valid = x.mean()>0 and ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3
            rows.append([key,tag,*x,x.mean(),ok.sum(),ok[::2].sum(),ok[1::2].sum(),valid])
            both &= valid
        ref = maximum if j<5 else perm[:,j]
        p = np.mean(ref>=perm[0,j]-1e-12)
        summary.append([key,perm[0,j],p,both,both and p<=.05])
    d = pd.DataFrame(rows,columns=["group","tag",*map(str,range(8)),"mean","wins","even","odd","passed"])
    s = pd.DataFrame(summary,columns="group statistic p consistency passed".split())
    return d,s


if __name__=="__main__":
    c,g = collect()
    d,s = audit(c,g)
    print(c.groupby(["tag","panel"])[["spikes","gng","total"]].mean())
    print(d[["group","tag","wins","even","odd","passed"]].to_string(index=False))
    print(s.to_string(index=False))
    for k,q in [("contacts",c),("scores",d),("summary",s)]:
        q.to_csv("docs/49zzfa-"+k+".csv",index=False)
    np.savez_compressed("docs/49zzfa-replay.npz",grams=g)
