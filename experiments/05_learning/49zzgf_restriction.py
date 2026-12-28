"""Fixed-trace two-terminal diagnostic in the archived branching histories."""
from importlib import import_module

import numpy as np
import pandas as pd

fz = import_module("49zzfz_spread")


def mask():
    _,mb = fz.fy.nodes()
    g = pd.read_csv("docs/49zzgb-order.csv").head(2)
    e = pd.read_csv("docs/49zzfy-edges.csv")
    m = mb.root.isin(e.target[(e.signed!=0)&e.pam.isin(g.root)]).to_numpy()
    assert m.sum()==12
    return m


def audit():
    p = fz.masks()
    _,mb = fz.fy.nodes()
    w = np.zeros((5068,30))
    w[p["index"],pd.Index(mb.root).get_indexer(p.mbon)] = p.weight
    with np.load("docs/49zzcb-weights.npz") as f:
        np.testing.assert_array_equal(w,f["matrix"])
    m = mask()
    rows,details = [],[]
    for tag in ["cs","co"]:
        d = pd.read_csv(f"docs/49zz{tag}-results.csv")
        with np.load(f"docs/49zz{tag}-replay.npz") as f:
            obs,traces = f["obs"],f["traces"]
        base = obs@w.sum(1)
        assert base.min()>0 and not traces[d.episode==1].any()
        after = d.episode>1
        losses = []
        for label,keep in [("all",np.ones(30,bool)),("pair",m),("complement",~m)]:
            loss = (obs*(1-fz.scale(4*traces))[:,None,:])@w[:,keep].sum(1)/base
            losses.append(loss)
            diff = loss[:,1]-loss[:,0]
            assert not diff[~after].any()
            if label=="all":
                ref = diff
            match = ref*diff>0
            ok = diff*np.where(d["first"]==d.sugar,-1,1)>0
            late = d[d.offset>=2].assign(hit=ok[d.offset>=2])
            triples = late.pivot(index=["initial","history","offset"],columns="arm",values="hit")
            joint = triples.all(axis=1)
            acq = ok[d.episode.between(2,4)].sum()
            stable = ok[d.offset==-1].sum()
            ret = ok[(d.offset==1)&(d.arm=="omit")].sum()
            initial = joint.groupby(level=0).sum()
            minimum = joint.groupby(level=1).sum().min()
            passed = (acq>=20 and stable>=7 and ret>=7 and triples.sum().min()>=14 and
                      joint.sum()>=12 and initial.min()>=6 and minimum>=1 and match[after].mean()>=.95)
            rows.append([tag,label,acq,stable,ret,*triples[["move","omit","stay"]].sum(),joint.sum(),
                         *initial,minimum,match[after].sum(),after.sum(),(diff[after]==0).sum(),passed])
            details.append(d[["history","initial","episode","arm","offset","sugar","first"]].assign(
                tag=tag,mask=label,first_loss=loss[:,0],second_loss=loss[:,1],correct=ok,match=match))
        np.testing.assert_allclose(losses[0],losses[1]+losses[2],atol=1e-12,rtol=0)
    return pd.DataFrame(rows,columns="tag mask acquisition stable returns move omit stay joint initial0 initial1 minimum agree trials ties passed".split()),pd.concat(details,ignore_index=True)


if __name__=="__main__":
    s,d = audit()
    print(s.to_string(index=False))
    print(d[(d["mask"]=="pair")&~d.match&(d.episode>1)].head(4).to_string(index=False))
    s.to_csv("docs/49zzgf-summary.csv",index=False)
    d.to_csv("docs/49zzgf-trials.csv",index=False)
