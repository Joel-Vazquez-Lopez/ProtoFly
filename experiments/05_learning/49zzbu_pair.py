"""49zzbu. Temporarily disconnect the four CB0473 to CB0573 edges."""
from contextlib import contextmanager
from importlib import import_module

import numpy as np
import pandas as pd

bp = import_module("49zzbp_specificity")
sources = [720575940607386290,720575940627083294]


@contextmanager
def disconnect(brain):
    syn = brain.synapses
    table = pd.read_csv("docs/49zzbt-bp.csv").set_index(["side","source"])
    idx = np.flatnonzero(np.isin(syn.j[:],[brain.index[t] for t in bp.cb]))
    cut = idx[np.isin(syn.i[idx],[brain.index[s] for s in sources])]
    assert len(cut)==4
    expected = {(brain.index[s],brain.index[t]):table.loc[(side,s),"weight"]*.275
                for s in sources for side,t in zip(["left","right"],bp.cb)}
    pairs = list(zip(syn.i[cut],syn.j[cut]))
    assert set(pairs)==set(expected)
    original = np.array(syn.w_[cut]).copy()
    np.testing.assert_allclose(original*1000,[expected[k] for k in pairs])
    try:
        syn.w_[cut] = 0.
        assert not syn.w_[cut].any()
        yield
    finally:
        syn.w_[cut] = original
        np.testing.assert_array_equal(syn.w_[cut],original)


def summarize(d):
    sugar = d[d.panel=="LB3c"].sort_values("history")
    other = d[d.panel=="LB3d"].sort_values("history")
    assert sugar.history.tolist()==other.history.tolist()==list(range(8))
    hit = (sugar.left>0)&(sugar.right>0)
    lost = hit&((sugar.cut_left==0)|(sugar.cut_right==0))
    false = (other.cut_left>0)&(other.cut_right>0)
    print("losses",lost.sum(),"false",false.sum(),"dependent",
          d.same.all() and bp.reliable(lost.to_numpy()) and bp.reliable(~false.to_numpy()))
    for side in ["left","right"]:
        atten = (sugar[side]>0)&(sugar["cut_"+side]*2<=sugar[side])
        print(side,atten.sum(),bp.reliable(atten.to_numpy()))
    print(d.groupby("panel").mean().T)


def main():
    with np.load("results/exp49j.npz") as g:
        roots = g["roots"]
    ids = np.searchsorted(roots,sources+bp.cb)
    rows = []
    for typ in bp.types:
        panel = np.searchsorted(roots,bp.bn.subtype_roots(typ))
        for h in range(8):
            pair = []
            for series in ["bp","bu"]:
                with np.load(f"results/exp49zz{series}_{typ}_{h}.npz") as r:
                    counts = r["whole"][0]
                    pair.append((counts[panel],r["early"][0,panel],
                                 [counts[panel].sum(),*counts[ids],r["mn9"][0],counts[r["indices"]].sum(),
                                  r["early"][0,r["indices"]].sum()]))
            same = all(np.array_equal(pair[0][i],pair[1][i]) for i in [0,1])
            rows.append([typ,h,same,*pair[0][2],*pair[1][2]])
    cols = "sensory upstream_left upstream_right left right mn9 late early".split()
    d = pd.DataFrame(rows,columns=["panel","history","same"]+cols+["cut_"+k for k in cols])
    summarize(d)
    d.to_csv("docs/49zzbu-contacts.csv",index=False)


if __name__=="__main__":
    main()
