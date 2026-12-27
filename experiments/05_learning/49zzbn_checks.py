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


def test_bilateral_contacts():
    bn = import_module("49zzbn_balanced")
    d = pd.read_csv("docs/49zzbn-contacts.csv")
    assert len(d)==32 and not d.duplicated(["history","panel","sugar"]).any()
    assert d.mn9_ok.eq((d.mn9>=30)==d.sugar).all()
    assert d.cb_ok.eq(((d.cb_left>0)&(d.cb_right>0))==d.sugar).all()
    for key in ["changed_early","changed_late","mn9"]:
        empty = d.query("sugar==0").pivot(index="history",columns="panel",values=key)
        np.testing.assert_array_equal(empty.reference,empty.balanced)
    cells = pd.read_csv("docs/49zzbn-cells.csv")
    assert len(cells)==4912 and cells.root.nunique()==307
    assert not cells.duplicated(["history","root","sugar"]).any()
    summary = import_module("49zzah_reward").summarize(cells)
    pd.testing.assert_frame_equal(summary,pd.read_csv("docs/49zzbn-summary.csv"))
    direct = cells.groupby(["root","sugar"]).spikes.mean().unstack()
    assert set(bn.responders(cells).index)<=set(direct.index[direct[1]-direct[0]>=1])
    targets = pd.read_csv("docs/49zzbl-targets.csv")
    for root,label in zip(targets.root,["pam10a","pam10b"]):
        j = cells[cells.root==root].merge(d.query("panel=='balanced'"),on=["history","sugar"])
        assert len(j)==16 and j.spikes.eq(j[label]).all()


def test_cross_panel_paths():
    paths = pd.read_csv("docs/49zzbo-paths.csv")
    nodes = pd.read_csv("docs/49zzbo-cells.csv")
    for panel in ["reference","balanced"]:
        p = paths[paths.panel==panel]
        n = nodes[nodes.panel==panel].set_index("root_id")
        assert n.index.is_unique and n.stimulated.sum()==20 and p.roots.is_unique
        delta = n[[f"d{i}" for i in range(8)]]
        assert n.passes.eq(((delta>0).sum(axis=1)>=7)&(delta.mean(axis=1)>=1)).all()
        lookup = n.passes.to_dict()
        for row in p.itertuples():
            seq = list(map(int,row.roots.split("/")))
            assert seq[0]==row.source and seq[-1]==row.pam and seq[-2]==row.last_input
            assert len(set(seq))==len(seq)==row.edges+1
            assert n.loc[seq[0],"stimulated"] and not n.loc[seq[1:],"stimulated"].any()
            assert next((i for i,k in enumerate(seq) if not lookup[k]),-1)==row.first_failure
    prior = pd.read_csv("docs/49zzai-paths.csv")
    pd.testing.assert_frame_equal(paths[paths.panel=="reference"][prior.columns].reset_index(drop=True),prior)
