"""First arrivals and competing input into left CB0480."""
from importlib import import_module

import numpy as np
import pandas as pd

fj = import_module("49zzfj_matched")
RIGHT,LEFT = 720575940630461660,720575940607386290


def collect():
    roots,u,v,w,ann,mb = import_module("49zzeb_fixed").graph()
    target = np.searchsorted(roots,fj.fi.TARGET)
    assert roots[target]==fj.fi.TARGET and target not in mb
    pre = u[v==target]
    e = pd.DataFrame(dict(source=roots[pre],weight=w[v==target],cell=ann.cell_type.iloc[pre].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[pre].fillna("untyped").to_numpy()))
    lookup = np.full(len(roots),-1)
    lookup[np.r_[pre,target]] = np.arange(len(pre)+1)
    assert target not in pre
    events = []
    for ix,c,t in fj.recordings():
        assert np.ravel_multi_index(ix,(16,2,2))==len(events)
        j = lookup[c]
        events.append(np.stack([j[j>=0],t[j>=0]],axis=1).astype(np.int32))
    return e,dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def first(x):
    return int(x.min()) if len(x) else 10000


def audit(e,events,lengths):
    assert len(lengths)==64 and lengths.sum()==len(events)
    relays = fj.fi.edges()
    ids = pd.Index(e.source)
    assert ids.is_unique
    selected = ids.get_indexer(relays.relay)
    assert (selected>=0).all()
    np.testing.assert_array_equal(e.weight.to_numpy()[selected],relays.w2)
    src = ids.get_loc(RIGHT)
    mask = ids.isin(relays.relay)
    w = e.weight.to_numpy()
    a,b = ids==RIGHT,ids==LEFT
    groups = dict(CB0499=a,CB0473=b,remaining=mask&~a&~b,other=(w>0)&~mask,
                  negative=w<0,total=w!=0,without=~a)
    with np.load("docs/49zzfj-replay.npz") as f:
        ref = f["n"].reshape(64,2,-1)
    trains,rows = [],[]
    drive = np.zeros((64,2,len(ids)),int)
    for i,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        j,t = ev.T
        assert (np.diff(t)>=0).all()
        r,s = t[j==src]+18,t[j==len(ids)]
        trains.append((r,s))
        for k,end in enumerate([1000,10000]):
            x = np.bincount(j[t<end],minlength=len(ids)+1)
            np.testing.assert_array_equal(x[np.r_[selected,len(ids)]],ref[i,k])
            drive[i,k] = np.bincount(j[t+18<end],minlength=len(ids)+1)[:-1]*w
    detail = []
    for i in range(16):
        for part in range(2):
            for panel in range(2):
                k = i*4+part*2+panel
                r,s = trains[k]
                delta = [first(np.setxor1d(x,y)) for x,y in zip(trains[i*4+panel],trains[i*4+panel+2])]
                detail.append([["co","cs"][i//8],i%8,"AB"[part],["LB3c","LB3d"][panel],
                               first(r),first(s),*delta,ref[k,0,0],ref[k,1,0],
                               *[drive[k,0,m].sum() for m in groups.values()]])
    d = pd.DataFrame(detail,columns=["tag","history","subset","panel","arrival","response","input_diff",
                                    "output_diff","early_spikes","total_spikes",*groups])
    z = drive.reshape(2,8,2,2,2,-1)
    changes = z[:,:,0,0]-z[:,:,1,0]
    contributors = e.copy()
    for k,tag in enumerate(["co","cs"]):
        c = d[(d.tag==tag)&(d.panel=="LB3c")]
        for subset in ["A","B","difference"]:
            q = c[c.subset==("A" if subset=="difference" else subset)]
            u,v = (q.input_diff,q.output_diff) if subset=="difference" else (q.arrival,q.response)
            hit = ((u<v)&(v<1000)).to_numpy()
            rows.append([tag,100,subset,np.nan,hit.sum(),hit[::2].sum(),hit[1::2].sum(),
                         hit.sum()>=7 and min(hit[::2].sum(),hit[1::2].sum())>=3])
        for j,ms in enumerate([100,1000]):
            contributors[f"{tag}_{ms}"] = changes[k,:,j].mean(0)
            for key,m in groups.items():
                diff = changes[k,:,j][:,m].sum(1)
                ok = diff>0
                rows.append([tag,ms,key,diff.mean(),ok.sum(),ok[::2].sum(),ok[1::2].sum(),fj.reliable(diff)])
    others = contributors[~a&~b].sort_values(["co_100","source"])
    leaders = pd.concat([others.tail(1),others.head(1)],ignore_index=True)
    return d,pd.DataFrame(rows,columns="tag ms group mean wins even odd passed".split()),leaders


if __name__=="__main__":
    e,data = collect()
    d,s,l = audit(e,**data)
    print(s.to_string(index=False))
    print(l.to_string(index=False))
    print(d.groupby(["tag","subset","panel"])[["early_spikes","total_spikes"]].agg(["min","max"]))
    for key,q in [("edges",e),("trials",d),("summary",s),("leaders",l)]:
        q.to_csv("docs/49zzfk-"+key+".csv",index=False)
    np.savez_compressed("docs/49zzfk-replay.npz",**data)
