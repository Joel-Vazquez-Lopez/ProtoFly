"""Replicated temporal signals in direct PAM afferents."""
from importlib import import_module

import numpy as np
import pandas as pd

dx = import_module("49zzdx_afferents")
CB = import_module("49zzdi_onset").CB


def collect(ids):
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    pos = np.searchsorted(roots,ids)
    np.testing.assert_array_equal(roots[pos],ids)
    lookup = np.full(len(roots),-1)
    lookup[pos] = np.arange(len(pos))
    events = []
    for ix,c,t in dx.dk.recordings():
        assert np.ravel_multi_index(ix,(2,2,2,8))==len(events)
        j = lookup[c]
        m = j>=0
        events.append(np.stack([j[m],t[m]],axis=1).astype(np.int16))
    return dict(ids=ids,events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def audit(ids,events,lengths):
    e = pd.read_csv("docs/49zzeb-edges.csv")
    n = pd.read_csv("docs/49zzeb-nodes.csv").set_index("root")
    np.testing.assert_array_equal(ids,np.union1d(e.source,CB))
    assert len(e)==4231 and e.source.nunique()==1747 and n.loc[e.target,"pam"].all()
    assert len(lengths)==64 and lengths.sum()==len(events)
    x = np.zeros((64,len(ids),11),int)
    late = np.zeros((64,len(ids)),int)
    for i,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        j,t = ev.T
        assert j.min()>=0 and t.min()>=0 and t.max()<10000
        late[i] = np.bincount(j[t>=1000],minlength=len(ids))
        t = t+18
        m = t<10000
        np.add.at(x[i],(j[m],t[m]//1000),1)
        # Negative ticks make earlier latency a positive contrast.
        x[i,:,10] = -2000
        np.maximum.at(x[i,:,10],j,-t)
    sources = np.unique(e.source)
    with np.load("docs/49zzeb-replay.npz") as f:
        np.testing.assert_array_equal(late[:,np.searchsorted(ids,sources)],
                                      f["x"].reshape(64,-1)[:,n.index.get_indexer(sources)])
    ref = pd.read_csv("docs/49zzdj-contacts.csv").sort_values(["tag","run","panel","history"])
    cb = late[:,np.searchsorted(ids,CB)]
    np.testing.assert_array_equal(cb,ref[["left","right"]].to_numpy())
    np.testing.assert_array_equal(cb.min(1)>=2,ref.panel=="LB3c")
    x = x.reshape(2,2,2,8,len(ids),11)
    diff = x[:,:,0]-x[:,:,1]
    noise = abs(x[:,0]-x[:,1]).mean((1,2))
    mean = diff.mean(2)
    direction = np.sign(mean[0,0])
    strict = diff*direction>0
    passed = ((strict.sum(2)>=7)&(strict[:,:,::2].sum(2)>=3)&(strict[:,:,1::2].sum(2)>=3)&
              (mean*direction>=np.r_[np.ones(10),100]))
    first = passed[0,0]
    second = first&passed[1,0]
    allsets = passed.all((0,1))
    final = allsets&(mean*direction>noise[:,None]).all((0,1))
    rows = []
    for control,m in [("PAM_inputs",np.isin(ids,sources)),("CB0573",np.isin(ids,CB))]:
        for label,sl in [("count",slice(0,10)),("latency",slice(10,11))]:
            for stage,y in zip(["bp","bs","reseeded","noise"],[first,second,allsets,final]):
                z = y[m,sl]
                rows.append([control,label,stage,z.size,z.sum(),z.any(1).sum()])
    i,j = np.nonzero(first)
    scale = np.where(j==10,10,1)
    q = pd.DataFrame(dict(source=ids[i],bin=j,control=np.isin(ids[i],CB),direction=direction[i,j],
                          transfer=second[i,j],reseeded=allsets[i,j],passed=final[i,j]))
    for k,tag in enumerate(["bp","bs"]):
        q[tag+"_noise"] = noise[k,i,j]/scale
        for r,run in enumerate(["dh","dj"]):
            q[tag+"_"+run] = mean[k,r,i,j]/scale
    hits = q[q.passed].merge(e,on="source")
    hits["side"] = hits.target.map(n.side)
    hits["favorable"] = hits.direction*hits.weight>0
    return pd.DataFrame(rows,columns="population metric stage tested passed sources".split()),q,hits


if __name__=="__main__":
    data = collect(np.union1d(pd.read_csv("docs/49zzeb-edges.csv").source,CB))
    s,q,h = audit(**data)
    print(s.to_string(index=False))
    print(q[q.passed].head(12).to_string(index=False))
    print(h.groupby(["side","favorable"]).target.nunique())
    for k,t in [("summary",s),("screen",q),("hits",h)]:
        t.to_csv("docs/49zzep-"+k+".csv",index=False)
    np.savez_compressed("docs/49zzep-replay.npz",**data)
