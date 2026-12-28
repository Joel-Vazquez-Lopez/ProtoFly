"""Fixed count-matched samples and descriptive removal of reliable sources."""
from importlib import import_module

import numpy as np
import pandas as pd

er = import_module("49zzer_distance")


def collect():
    roots,u,v,w,ann,dist = er.graph()
    x,active,sign = er.counts(roots)
    first = (dist==1)&active
    second = (dist==2)&active&~np.isin(roots,er.eq.ep.CB)
    selected = second&(sign!=0)
    assert (first.sum(),second.sum(),selected.sum())==(233,3304,52)
    source_ids = np.flatnonzero(second)
    with np.load("docs/49zzer-replay.npz") as f:
        np.testing.assert_array_equal(er.gram(x[:,first]),f["matrices"][1])
        np.testing.assert_array_equal(er.gram(x[:,second]),f["matrices"][3])
    paths = pd.read_csv("docs/49zzeb-paths.csv")
    mask = (selected|np.isin(roots,er.eq.ep.CB))[u]&(dist[v]==1)
    links = pd.DataFrame(dict(source=roots[u[mask]],relay=roots[v[mask]],w1=w[mask]))
    last = (dist[u]==1)&(dist[v]==0)
    edges = pd.DataFrame(dict(relay=roots[u[last]],target=roots[v[last]],w2=w[last]))
    keys = ["source","relay","w1","target","w2"]
    joined = links.merge(edges,on="relay")
    pd.testing.assert_frame_equal(joined[keys].sort_values(keys,ignore_index=True),
                                  paths[keys].sort_values(keys,ignore_index=True),check_dtype=False)
    assert len(paths)==342
    paths = paths[~paths.source.isin(er.eq.ep.CB)].copy()
    assert len(paths)==340 and set(paths.source)==set(roots[selected])
    paths["active"] = active[np.searchsorted(roots,paths.relay)]
    paths["relay_side"] = ann.side.iloc[np.searchsorted(roots,paths.relay)].fillna("untyped").to_numpy()
    paths["aligned"] = ~paths.incomplete&(paths.net==paths.relay_prediction)
    return dict(ids=roots[source_ids],responsive=selected[source_ids],diff=x[:,second]),paths


def draws():
    rng = np.random.default_rng(490519)
    return np.stack([rng.choice(3304,233,replace=False) for _ in range(256)])


def audit(ids,responsive,diff):
    assert (np.diff(ids)>0).all() and responsive.sum()==52 and diff.shape==(32,3304,10)
    with np.load("docs/49zzer-replay.npz") as f:
        np.testing.assert_array_equal(er.gram(diff),f["matrices"][3])
        baseline = f["matrices"][1]
    rows = []
    for label,g in [("direct",baseline),("remaining",er.gram(diff[:,~responsive])),
                    ("responsive",er.gram(diff[:,responsive]))]:
        scores,passes,p = er.score(g)
        rows.append([label,*(scores>0).sum(-1).ravel(),passes.sum(),p[0],np.mean(p>=p[0]-1e-12)])
    trials = []
    for i,idx in enumerate(draws()):
        scores,passes,_ = er.score(er.gram(diff[:,idx]))
        wins = (scores>0).sum(-1)
        trials.append([i,responsive[idx].sum(),*wins.ravel(),wins.min(),passes.sum(),passes.all()])
    return (pd.DataFrame(rows,columns="group bp_dh bp_dj bs_dh bs_dj sets cosine p".split()),
            pd.DataFrame(trials,columns="draw responsive bp_dh bp_dj bs_dh bs_dj worst sets passed".split()))


if __name__=="__main__":
    data,p = collect()
    d,t = audit(**data)
    print(d.to_string(index=False))
    print("passing",t.passed.sum(),"median",t.worst.median())
    print(t.groupby("responsive").passed.agg(["sum","size"]))
    print(p.groupby(["active","silent","aligned"]).agg(dict(source="nunique",relay="nunique",target="size")))
    print(p.groupby(["relay_side","active"]).relay.nunique())
    for k,g in [("summary",d),("draws",t),("paths",p)]:
        g.to_csv("docs/49zzes-"+k+".csv",index=False)
    np.savez_compressed("docs/49zzes-replay.npz",**data)
