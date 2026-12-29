"""Excitation-only candidate trains through all positive PAM links."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

hi = import_module("49zzhi_candidates")
ha = import_module("49zzha_partners")
read = hi.read
kernel = hi.hd.filter_kicks


def summary(df,x):
    pos = hi.masks()
    hit = x>7
    df["peak"] = x.max(0)
    df["hits"] = hit[pos].sum(0)
    df["controls"] = hit[~pos].sum(0)
    df["reliable"] = hi.reliable(hit)
    df["selective"] = hi.reliable(hit)&~hit[~pos].any(0)
    return df


def audit(ids,events,lengths):
    links,src,_ = hi.layout()
    pam = ha.targets()
    e = read("ha-edges")
    j = np.searchsorted(ids,e.source)
    np.testing.assert_array_equal(ids,np.union1d(e.source,pam))
    w = csr_matrix((e.weight.to_numpy(dtype=float),(np.searchsorted(pam,e.target),j)),shape=(17,len(ids)))
    edges = e[e.source.isin(src)&(e.weight>0)].rename(columns={"target":"pam"}).reset_index(drop=True)
    edges["listed"] = pd.MultiIndex.from_frame(edges[["source","pam"]]).isin(pd.MultiIndex.from_frame(links[["source","pam"]]))
    assert edges.listed.sum()==72
    u,v = np.searchsorted(src,edges.source),np.searchsorted(pam,edges.pam)
    route = csr_matrix((edges.weight.to_numpy(dtype=float),(v,u)),shape=(17,len(src)))
    with np.load("docs/49zzha-replay.npz") as f:
        ref = f["counts"]
    with np.load("docs/49zzfs-metrics.npz") as f:
        cells,_,_ = hi.gz.gy.fs.ei.layout()
        peaks = f["peak"][:,pd.Index(cells.root).get_indexer(pam)]
    with np.load("docs/49zzhi-replay.npz") as f:
        data = dict(f)
    with np.load("docs/49zzhi-metrics.npz") as f:
        positive = f["values"][:,1]
    records,alone,without,counts = [],[],[],[]
    for i,(ev,(_,exc,_,_)) in enumerate(zip(hi.gz.gy.split(events,lengths),hi.drives(**data),strict=True)):
        c,t = ev.T
        np.testing.assert_array_equal(np.bincount(c,minlength=len(ids)),ref[i])
        assert not np.isin(ids[c],src).any()
        x = csr_matrix((np.ones(len(t)),(c,t)),shape=(len(ids),9981))
        base = kernel(.275*(w@x).toarray())
        np.testing.assert_allclose(kernel(.275*(w.maximum(0)@x).toarray()).max(1),peaks[i],atol=1e-8)
        impulses = np.zeros_like(exc)
        for k in np.flatnonzero(positive[i]>7):
            spikes = hi.hf.spikes(exc[k])
            assert spikes[0]==np.flatnonzero(kernel(exc[k])>7)[0]+19
            impulses[k,spikes[spikes<9981]] = .275
        counts.append(np.rint(impulses.sum(1)/.275).astype(int))
        traces = kernel(impulses)
        added = route@traces
        combined = base+added
        records.append([np.maximum(0,q.max(1)) for q in [base,added,combined]])
        alone.append(traces.max(1)[u]*edges.weight.to_numpy())
        without.append(np.maximum(0,(combined[v]-edges.weight.to_numpy()[:,None]*traces[u]).max(1)))
    values = np.asarray(records)
    s = []
    for mode,x in zip(["baseline","added","combined"],values.transpose(1,0,2)):
        s.append(summary(pd.DataFrame(dict(pam=pam,mode=mode)),x))
    d = summary(edges,np.asarray(alone))
    lost = (values[:,2,v]>7)&(np.asarray(without)<=7)
    d["lost_reward"] = lost[hi.masks()].sum(0)
    d["lost_control"] = lost[~hi.masks()].sum(0)
    return d,pd.concat(s,ignore_index=True),dict(peaks=values,alone=alone,without=without,counts=counts)


if __name__=="__main__":
    _,data = hi.gz.gy.collect(ha.targets())
    d,s,metrics = audit(**data)
    print(d[(d.peak>7)|(d.lost_reward>0)].round(3).to_string(index=False))
    print(s[(s["mode"]=="combined")&(s.peak>7)].round(3).to_string(index=False))
    print(d.shape,s.groupby("mode").peak.max())
    d.to_csv("docs/49zzhj-links.csv",index=False)
    s.to_csv("docs/49zzhj-summary.csv",index=False)
    np.savez_compressed("docs/49zzhj-replay.npz",**data)
    np.savez_compressed("docs/49zzhj-metrics.npz",**metrics)
