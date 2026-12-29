"""Fresh stimulus audit and fixed full and half-second contact outcomes."""
from importlib import import_module

import numpy as np
import pandas as pd

ho = import_module("49zzho_fresh")
hn = import_module("49zzhn_removals")
ff = ho.ff
NAMES = hn.NAMES[3:]+["bilateral"]


def collect():
    cs,rs,events = [],[],[]
    for q in ho.seeds().itertuples():
        with np.load(f"results/exp49zzho_{q.tag}_{q.history}.npz") as r:
            assert r["seed"]==q.seed
            np.testing.assert_array_equal(r["trio"],ho.sources())
            np.testing.assert_array_equal(r["roots"],[*ff.fd.leaders().source,*ff.CB,
                                          *ff.bn.subtype_roots("LB3c"),*ff.bn.subtype_roots("LB3d")])
            cs.append(r["counts"])
            rs.append(r["readouts"])
            for i in range(9):
                events.append(np.stack([r[f"c{i}"],r[f"t{i}"]],axis=1))
    return dict(counts=np.array(cs),readouts=np.array(rs),events=np.concatenate(events),
                lengths=np.array(list(map(len,events))),roots=ho.sources())


def audit(counts,readouts,events,lengths,roots):
    pd.testing.assert_frame_equal(ho.seeds(),hn.read("ho-seeds"))
    np.testing.assert_array_equal(roots,ho.sources())
    np.testing.assert_array_equal(roots[:2],ff.CB)
    d,_ = ff.audit(counts,readouts)
    d["seed"] = np.tile(ho.seeds().seed,9)
    assert len(lengths)==144 and lengths.sum()==len(events)
    assert hn.read("hn-lock").iloc[0,3:].eq(60).all()
    rows = []
    for i,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        h,a = divmod(i,9)
        c,t = ev.T
        assert ((t>=0)&(t<10000)).all() and (np.diff(t)>=0).all() and np.isin(c,[0,1,2]).all()
        for j,ms in enumerate(ff.fd.DURATIONS):
            np.testing.assert_array_equal(np.bincount(c[t<ms*10],minlength=3)[:2],counts[h,a,j,3:5])
        effective = t+19<10000
        weighted = np.eye(3,dtype=int)[c[effective]]*[5,7,6]
        trajectory = weighted.cumsum(0)@hn.MASKS[3:].T
        latencies = []
        for trace in trajectory.T:
            hits = np.flatnonzero(trace>60)
            latencies.append((t[hits[0]]+19)/10 if len(hits) else -1.)
        second = [t[(c==k)&(t>=1000)] for k in (0,1)]
        latencies.append(max(z[1] for z in second)/10 if all(len(z)>=2 for z in second) else -1.)
        rows.append([a*16+h,*(weighted.sum(0)@hn.MASKS[3:].T),*latencies])
    x = pd.DataFrame(rows,columns=["index",*NAMES[:-1],*[k+"_ms" for k in NAMES]]).set_index("index")
    d = d.join(x)
    np.testing.assert_array_equal(d.bilateral_ms>=0,d[["left","right"]].min(axis=1)>=2)
    stats,groups = [],[]
    for name in NAMES:
        latency = d[name+"_ms"]
        for limit in [500,1000]:
            hit = (latency>=0)&(latency<limit)
            y = d.panel=="LB3c"
            passes = []
            for (tag,arm,panel),q in d.groupby(["tag","arm","panel"]):
                z = hit[q.index].to_numpy()
                passed = hn.hm.hk.hi.gz.gy.fs.reliable(z[None,:]) if panel=="LB3c" else not z.any()
                groups.append([name,limit,tag,arm,panel,z.sum(),z[::2].sum(),z[1::2].sum(),passed])
                passes.append(passed)
            ties = (d[name]==60).sum() if name!="bilateral" else 0
            stats.append([name,limit,hit[y].sum(),hit[~y].sum(),ties if limit==1000 else -1,
                          latency[hit&y].median(),all(passes)])
    return (d,pd.DataFrame(groups,columns="rule ms tag arm panel hits even odd passed".split()),
            pd.DataFrame(stats,columns="rule ms hits errors ties median_ms passed".split()))


if __name__=="__main__":
    data = collect()
    d,g,s = audit(**data)
    print(s.to_string(index=False))
    print(d[(d.subset7_ms>=0)!=(d.panel=="LB3c")][["tag","seed","arm","panel","subset7"]])
    print(d.groupby("panel").subset7.agg(["min","max"]))
    for key,q in zip(["trials","groups","summary"],[d,g,s]):
        q.to_csv("docs/49zzho-"+key+".csv",index=False)
    np.savez_compressed("docs/49zzho-replay.npz",**data)
