"""Reconcile region-specific signed input contributions before pooling."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

ev = import_module("49zzev_dilution")


def collect():
    edges = pd.read_csv("docs/49zzeu-edges.csv")
    pieces = []
    for frame in pd.read_csv("data/raw/flywire/connections_princeton.csv.gz",chunksize=250000,
                             usecols=["pre_root_id","post_root_id","syn_count","neuropil"]):
        frame = frame.rename(columns={"pre_root_id":"source","post_root_id":"target"})
        pieces.append(frame[frame.target.isin(edges.target)].merge(edges,on=["source","target"],validate="many_to_one"))
    d = pd.concat(pieces,ignore_index=True)
    d["neuropil"] = d.neuropil.fillna("unassigned")
    d["signed"] = d.syn_count*np.sign(d.weight)
    return d.groupby(["source","target","neuropil"],as_index=False).signed.sum()


def partition(e,ids,targets):
    raw = pd.read_csv("docs/49zzeu-edges.csv").set_index(["source","target"]).weight.sort_index()
    signed = e.groupby(["source","target"]).signed.sum()
    absolute = e.signed.abs().groupby([e.source,e.target]).sum()
    pd.testing.assert_series_equal(raw,signed,check_names=False,check_dtype=False)
    pd.testing.assert_series_equal(raw.abs(),absolute,check_names=False,check_dtype=False)
    for region,g in e.groupby("neuropil"):
        cols = pd.Index(ids).get_indexer(g.source)
        rows = pd.Index(targets).get_indexer(g.target)
        assert (rows>=0).all()
        m = cols>=0
        mat = csr_matrix((g.signed.to_numpy()[m],(rows[m],cols[m])),shape=(len(targets),len(ids)))
        yield region,g,mat


def audit(e):
    ids,x,_,targets,active,ref,mat = ev.data()
    total = np.zeros((32,len(targets),10))
    rows,perms = [],[]
    for region,g,part in partition(e,ids,targets):
        used = np.unique(part.nonzero()[0])
        if len(used):
            y = ev.project(part[used],x)
            total[:,used] += y
            gram = ev.er.gram(y)
            energy = (y*y).sum((0,2))
        else:
            gram = np.zeros((32,32))
            energy = np.zeros(0)
        scores,passes,p = ev.er.score(gram)
        perms.append(p)
        wins = (scores>0).sum(-1)
        j = used[energy.argmax()] if energy.sum() else None
        rows.append([region,g.source.nunique(),g.target.nunique(),g.signed.abs().sum(),
                     *wins.ravel(),wins.min(),passes.sum(),p[0],targets[j] if j is not None else -1,
                     energy.max()/energy.sum() if j is not None else 0,active[j] if j is not None else False])
    np.testing.assert_array_equal(total,ev.project(mat,x))
    np.testing.assert_array_equal(ev.er.gram(total),ref)
    s = pd.DataFrame(rows,columns="region sources targets contacts bp_dh bp_dj bs_dh bs_dj worst sets cosine leader share active".split())
    maximum = np.max(perms,axis=0)
    s["adjusted_p"] = (maximum[None,:]>=s.cosine.to_numpy()[:,None]-1e-12).mean(1)
    s["passed"] = (s.sets==4)&(s.adjusted_p<=.05)
    return s.sort_values(["passed","worst","cosine","region"],ascending=[False,False,False,True],ignore_index=True)


if __name__=="__main__":
    e = collect()
    s = audit(e)
    print(len(s),s.passed.sum(),s.contacts.sum())
    print(s.head(10).to_string(index=False))
    e.to_csv("docs/49zzew-edges.csv",index=False)
    s.to_csv("docs/49zzew-summary.csv",index=False)
