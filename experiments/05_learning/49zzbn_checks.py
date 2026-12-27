"""Cross-check replay sensitivity, sensory provenance and paired controls."""
from importlib import import_module

import numpy as np
import pandas as pd


def test_strength():
    bk = import_module("49zzbk_strength")
    d = pd.read_csv("docs/49zzbk-windows.csv")
    assert len(d)==112 and (d.error<=1e-6).all()
    for f in [2,4]:
        assert ((d.ratio<f)==(d[f"step{f}"]>=0)).all()
    pd.testing.assert_frame_equal(bk.summary(d),pd.read_csv("docs/49zzbk-summary.csv"))
    # Analytic response to a single kick from rest.
    t = np.arange(1,201)*.1
    kernel = (np.exp(-t/20)-np.exp(-t/5))/3
    train = np.zeros(len(t))
    train[0] = 15
    v = np.r_[-52,-52+15*kernel]
    _,ratio,hit2,hit4 = bk.measure(v,[0],{1:train})
    np.testing.assert_allclose(ratio,7/(15*kernel.max()))
    assert hit2==-1 and hit4==np.flatnonzero(60*kernel>7)[0]


def test_focal_counts():
    bl = import_module("49zzbl_lb4b")
    d = pd.read_csv("docs/49zzbl-windows.csv")
    f = d[d.root==bl.FOCAL]
    assert len(d)==160 and len(f)==16 and (f.inside+f.inferred_tail==f.late).all()
    trains = pd.read_csv("docs/49zzbj-sources.csv")
    a = trains[(trains.mid==bl.CB)&(trains.source==bl.FOCAL)]
    assert a.sugar.eq(1).all()
    np.testing.assert_array_equal(f[f.sugar==1].sort_values("history").inside,a.sort_values("history").events)
    out = pd.read_csv("docs/49zzbl-summary.csv").set_index("root")
    assert out.stimulated.eq(out.side=="left").all() and not out.endogenous.any()
    np.testing.assert_allclose(a.weight,out.loc[bl.FOCAL,"cb_weight"]*.275)
    for i,k in enumerate(["empty","sugar"]):
        np.testing.assert_allclose(d[d.sugar==i].groupby("root").late.mean(),out.sort_index()[k])


def test_subtraction():
    bm = import_module("49zzbm_sensory")
    d = pd.read_csv("docs/49zzbm-windows.csv")
    m = d.pivot(index=["history","sugar"],columns="mode",values="mean_v")
    np.testing.assert_allclose(m.intact+m.none,m.omit+m["only"],rtol=0,atol=1e-6)
    pd.testing.assert_frame_equal(bm.summarize(d),pd.read_csv("docs/49zzbm-summary.csv"))
    ref = pd.read_csv("docs/49zzbk-windows.csv").query("mid==720575940613361010")
    j = ref.merge(d[d["mode"]=="intact"],on=["history","sugar"],validate="one_to_one")
    assert len(j)==16 and j.step4_x.eq(j.step4_y).all()


def test_bilateral_panel():
    bn = import_module("49zzbn_balanced")
    d = pd.read_csv("docs/49zzbm-coverage.csv").set_index("root_id")
    swaps = bn.panel()
    a,b = d.loc[list(swaps)],d.loc[list(swaps.values())]
    assert len(a)==len(b)==10 and b.index.is_unique and a.selected.all()
    assert a.side.eq("left").all() and b.side.eq("right").all()
    np.testing.assert_array_equal(a.cell_type,b.cell_type)
    np.testing.assert_array_equal(a.signed_outputs>0,b.signed_outputs>0)
