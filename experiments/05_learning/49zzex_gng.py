"""Check whether regional transfer survives other inputs and recipient spiking."""
from importlib import import_module

import numpy as np
import pandas as pd

ew = import_module("49zzew_regions")
et = import_module("49zzet_projection")
eb = et.er.eb
LEADER = 720575940634260636


def regional():
    ids,x,_,targets,active,_,mat = ew.ev.data()
    e = pd.read_csv("docs/49zzew-edges.csv")
    _,g,p = next(q for q in ew.partition(e,ids,targets) if q[0]=="GNG")
    m = np.isin(targets,g.target)
    assert m.sum()==51
    return targets[m],active[m],ew.ev.project(p[m],x),ew.ev.project(mat[m],x),g


def collect():
    targets,active,y,second,g = regional()
    ids,act,stages = et.project()
    idx = pd.Index(ids).get_indexer(targets)
    np.testing.assert_array_equal(ids[idx],targets)
    np.testing.assert_array_equal(act[idx],active)
    np.testing.assert_array_equal(second,stages[2][:,idx])
    roots,u,v,w,ann,_ = eb.graph()
    j = np.searchsorted(roots,LEADER)
    assert ann.cell_type.iloc[j]=="LAL119" and ann.side.iloc[j]=="right"
    pam = pd.read_csv("docs/49zzeb-edges.csv")
    outgoing = pam[pam.source==LEADER]
    assert len(outgoing)==1 and outgoing.target.iloc[0]==720575940627390507 and outgoing.weight.iloc[0]==11
    m = v==j
    e = pd.DataFrame(dict(source=roots[u[m]],weight=w[m],cell=ann.cell_type.iloc[u[m]].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[u[m]].fillna("untyped").to_numpy()))
    e["gng"] = e.source.map(g[g.target==LEADER].set_index("source").signed).fillna(0).astype(int)
    n = np.zeros((2,2,2,8,len(e)),int)
    for ix,c,t in eb.dx.dk.recordings():
        assert not (c==j).any()
        n[ix] = np.bincount(c[t>=1000],minlength=len(roots))[u[m]]
    return e,dict(counts=n,total=stages[5][:,idx],output=stages[6][:,idx])


def audit(e,counts,total,output):
    targets,active,y,second,g = regional()
    assert np.array_equal(targets[(y*y).sum((0,2)).argmax()],LEADER)
    leader = targets==LEADER
    assert not active[leader].any()
    masks = {"all":np.ones(len(targets),bool),"leader":leader,"remaining":~leader,"active":active}
    rows,perms = [],[]
    for stage,x in [("GNG",y),("second",second),("total",total),("output",output)]:
        for label,m in masks.items():
            scores,passed,p = et.er.score(et.er.gram(x[:,m]))
            perms.append(p)
            rows.append([stage,label,m.sum(),*(scores>0).sum(-1).ravel(),passed.sum(),p[0]])
    s = pd.DataFrame(rows,columns="stage group n bp_dh bp_dj bs_dh bs_dj sets cosine".split())
    maximum = np.max(perms,axis=0)
    s["p"] = (maximum[None,:]>=s.cosine.to_numpy()[:,None]-1e-12).mean(1)
    s["passed"] = (s.sets==4)&(s.p<=.05)
    original = pd.read_csv("docs/49zzew-summary.csv").query("region=='GNG'").iloc[0]
    np.testing.assert_allclose(s.cosine.iloc[0],original.cosine)
    nodes = pd.read_csv("docs/49zzeb-nodes.csv")
    j = pd.Index(nodes[nodes.mid].root).get_loc(LEADER)
    with np.load("docs/49zzeb-replay.npz") as f:
        np.testing.assert_array_equal(counts@e.weight.to_numpy(),f["net"][...,j])
    details,rankings = [],[]
    for label,col in [("GNG","gng"),("total","weight")]:
        z = counts*e[col].to_numpy()
        net = z.sum(-1,keepdims=True)
        sign,mean,noise = eb.dx.classify(net,False)
        diff = (z[:,:,0]-z[:,:,1]).mean(2)
        q = e[e[col]!=0].copy()
        for k,tag in enumerate(["bp","bs"]):
            for r,run in enumerate(["dh","dj"]):
                q[tag+"_"+run] = diff[k,r,q.index]
                for i,panel in enumerate(["LB3c","LB3d"]):
                    a = z[k,r,i]
                    details.append([label,tag,run,panel,a.clip(min=0).sum(1).mean(),a.clip(max=0).sum(1).mean(),
                                    a.sum(1).mean(),mean[k,r,0],noise[k,0],sign[0]])
        q["scope"] = label
        rankings.append(q.assign(magnitude=q.bp_dh.abs()).sort_values(["magnitude","source"],ascending=[False,True]).head(3))
    return s,pd.DataFrame(details,columns="scope tag run panel positive negative net delta noise direction".split()),pd.concat(rankings,ignore_index=True)


if __name__=="__main__":
    e,data = collect()
    s,d,r = audit(e,**data)
    print(s.to_string(index=False))
    print(d[d.panel=="LB3c"].to_string(index=False))
    print(r.to_string(index=False))
    for k,q in [("edges",e),("summary",s),("inputs",d),("leaders",r)]:
        q.to_csv("docs/49zzex-"+k+".csv",index=False)
    np.savez_compressed("docs/49zzex-replay.npz",**data)
