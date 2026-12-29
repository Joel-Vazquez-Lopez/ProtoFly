"""Reconstruct the 49 candidate inputs with recorded event timing."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

hc = import_module("49zzhc_silent")
hd = import_module("49zzhd_gain")
hf = import_module("49zzhf_pam11")
gz = hc.gz
read = gz.read


def layout():
    links = read("hh-candidates")
    posts = np.unique(links.source)
    assert len(posts)==49 and len(links)==72 and np.isin(posts,hc.targets()).all()
    ref = read("ha-edges").rename(columns={"target":"pam"})
    assert len(links.merge(ref))==72
    e = read("hc-edges")
    return links,posts,e[e.target.isin(posts)].reset_index(drop=True)


def collect():
    _,posts,e = layout()
    roots,u,v,w,_,_ = import_module("49zzbl_lb4b").graph()
    m = np.isin(roots[v],posts)&(w!=0)
    ref = pd.DataFrame(dict(source=roots[u[m]],target=roots[v[m]],weight=w[m]))
    pd.testing.assert_frame_equal(e[list(ref)],ref,check_dtype=False)
    ids = np.union1d(e.source,posts)
    j = np.searchsorted(roots,ids)
    np.testing.assert_array_equal(roots[j],ids)
    lookup = np.full(len(roots),-1)
    lookup[j] = np.arange(len(ids))
    events = []
    for i,c,t in gz.gy.fs.recordings():
        assert i==len(events)
        keep = (lookup[c]>=0)&(t+19<10000)
        events.append(np.stack([lookup[c[keep]],t[keep]],axis=1).astype(np.int32))
    return dict(ids=ids,events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def capacity():
    kernel = hd.filter_kicks(np.r_[.275,np.zeros(9999)])
    blocks = sorted([kernel[i:i+22].max() for i in range(0,len(kernel),22)],reverse=True)
    return np.r_[0,np.cumsum(blocks)]


def masks():
    pos = read("hd-contacts").panel.str.endswith("_c").to_numpy()
    np.testing.assert_array_equal(np.flatnonzero(pos),np.r_[0:64:2,64:112:3])
    return pos


def reliable(x):
    return gz.gy.fs.reliable(x[masks()].reshape(6,8,-1))


def drives(ids,events,lengths):
    _,posts,e = layout()
    np.testing.assert_array_equal(ids,np.union1d(e.source,posts))
    all_ids = np.union1d(read("hc-edges").source,hc.targets())
    with np.load("docs/49zzhc-replay.npz") as f:
        counts = f["counts"][:,np.searchsorted(all_ids,ids)]
    _,plastic,out = gz.contributions(e,counts,posts)
    assert not out.any()
    if plastic.any():
        pairs = read("fy-plastic").set_index(["kc","mbon"])
        ix = pairs.loc[pd.MultiIndex.from_frame(e.loc[plastic,["source","target"]]),"index"]
        scales = gz.factors()[:,ix]
    j,k = np.searchsorted(posts,e.target),np.searchsorted(ids,e.source)
    cap = capacity()
    for i,ev in enumerate(gz.gy.split(events,lengths)):
        c,t = ev.T
        np.testing.assert_array_equal(np.bincount(c,minlength=len(ids)),counts[i])
        weight = e.weight.to_numpy(dtype=float,copy=True)
        if plastic.any():
            weight[plastic] *= scales[i]
        mat = csr_matrix((weight,(j,k)),shape=(len(posts),len(ids)))
        x = csr_matrix((np.ones(len(t)),(c,t)),shape=(len(ids),9981))
        plus = mat.maximum(0)
        yield (.275*(mat@x).toarray(),.275*(plus@x).toarray(),plus@cap[counts[i]],
               plus.sign()@(counts[i]>0))


def audit(**data):
    links,posts,e = layout()
    peaks = []
    for signed,exc,bound,active in drives(**data):
        a,b = [np.maximum(hd.filter_kicks(z).max(1),0) for z in [signed,exc]]
        assert (a<=b+1e-8).all() and (b<=bound+1e-8).all()
        peaks.append([a,b,bound,active])
    values = np.asarray(peaks)
    s = links.drop_duplicates("source").set_index("source").loc[posts,["cell","side"]].reset_index()
    s["destinations"] = links.groupby("source").size().loc[posts].to_numpy()
    s["inputs"] = e.groupby("target").size().loc[posts].to_numpy()
    s["max_active_positive"] = values[:,3].max(0).astype(int)
    pos = masks()
    for name,x in zip(["signed","positive","budget"],values.transpose(1,0,2)[:3]):
        hit = x>7
        s[name+"_peak"] = x.max(0)
        s[name+"_hits"] = hit[pos].sum(0)
        s[name+"_controls"] = hit[~pos].sum(0)
        s[name+"_reliable"] = reliable(hit)
        s[name+"_selective"] = reliable(hit)&~hit[~pos].any(0)
    s["stage"] = np.select([s.max_active_positive==0,s.budget_peak<=7,s.positive_peak<=7,s.signed_peak<=7],
                           ["no_arrival","count","timing","inhibition"],"signed")
    return s,values


if __name__=="__main__":
    data = collect()
    s,v = audit(**data)
    print(s.stage.value_counts())
    print(s.filter(regex="reliable|selective").sum())
    print(s.nlargest(10,"positive_peak").iloc[:,:14].round(3).to_string(index=False))
    s.to_csv("docs/49zzhi-sources.csv",index=False)
    np.savez_compressed("docs/49zzhi-metrics.npz",values=v)
    np.savez_compressed("docs/49zzhi-replay.npz",**data)
