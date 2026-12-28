"""Audit same-input paired panels, onset sensitivity and signed drive."""
from importlib import import_module

import numpy as np
import pandas as pd

bp = import_module("49zzbp_specificity")


def test_panel_selection():
    d = pd.read_csv("docs/49zzbm-coverage.csv").set_index("root_id")
    for typ in bp.types:
        selected = d.loc[bp.bn.subtype_roots(typ)]
        assert selected.cell_type.eq(typ).all() and (selected.signed_outputs>0).all()
        assert selected.side.tolist()==["left"]*6+["right"]*6


def test_onset_screen():
    br = import_module("49zzbr_onset")
    c = pd.read_csv("docs/49zzbr-cells.csv")
    assert len(c)==1535 and not c.duplicated(["root","panel"]).any()
    for r in pd.read_csv("docs/49zzbr-summary.csv").itertuples():
        sub = c if r.side=="all" else c[c.side==r.side]
        a,b = (sub[sub.panel==k].sort_values("root")[[f"h{i}" for i in range(8)]].to_numpy().T
               for k in [r.test,r.base])
        delta = a-b
        assert br.gate(delta).sum()==r.individual and br.gate(delta.sum(1))==r.passed
        assert delta.sum(1).mean()==r.gain and (delta.sum(1)>0).sum()==r.wins


def test_subtype_readouts():
    for series in ["bp","bs"]:
        c = pd.read_csv(f"docs/49zz{series}-contacts.csv")
        assert c.minimum.min()>0 and len(c)==16
        a,b = (c[c.panel==k].sort_values("history") for k in bp.types)
        assert .9<=a.sensory.mean()/b.sensory.mean()<=1.1
        assert c.cb.eq((c.left>0)&(c.right>0)).all()
        assert bp.reliable(a.cb.to_numpy()) and bp.reliable(~b.cb.to_numpy())
        assert c.detected.eq(c.mn9>=30).all()
        p = pd.read_csv(f"docs/49zz{series}-pam.csv")
        assert p.root.nunique()==307 and len(p)==4912
        keys = ["panel","history"]
        pd.testing.assert_series_equal(p.groupby(keys).spikes.sum(),c.set_index(keys).late.sort_index(),
                                       check_names=False)


def test_indirect_drive():
    for series,inputs in [("bp","bq"),("bs","bs")]:
        d = pd.read_csv(f"docs/49zz{inputs}-inputs.csv")
        assert d.direct.eq(d[bp.types+["LB3b","LB4b"]].sum(axis=1)).all()
        assert d.majority.eq((d.positive_total>0)&(2*d.positive_selected>=d.positive_total)).all()
        s = pd.read_csv(f"docs/49zzbt-{series}.csv")
        delta = s[[f"d{i}" for i in range(8)]]
        assert s.passes.eq((delta.mean(axis=1)>=1)&((delta>0).sum(axis=1)>=7)).all()
        assert s.reverse.eq((delta.mean(axis=1)<=-1)&((delta<0).sum(axis=1)>=7)).all()
        np.testing.assert_allclose(delta.mean(axis=1)*s.weight,s.gain)
        np.testing.assert_allclose(s.groupby("side").share.sum(),1)
        assert not s.duplicated(["side","source"]).any()


def test_pair_restoration():
    from types import SimpleNamespace
    import pytest
    bu = import_module("49zzbu_pair")
    weights = np.array([39,50,37,46,99.])*0.000275
    syn = SimpleNamespace(i=np.array([0,0,1,1,4]),j=np.array([2,3,2,3,2]),w_=weights.copy())
    brain = SimpleNamespace(index={k:i for i,k in enumerate(bu.sources+bp.cb)},synapses=syn)
    with pytest.raises(RuntimeError):
        with bu.disconnect(brain):
            assert not syn.w_[:4].any() and syn.w_[4]==weights[4]
            raise RuntimeError("deliberate interruption")
    np.testing.assert_array_equal(syn.w_,weights)


def test_pair_contacts():
    cut = pd.read_csv("docs/49zzbu-contacts.csv")
    intact = pd.read_csv("docs/49zzbp-contacts.csv")
    assert len(cut)==16
    for key in ["left","right","mn9","sensory","early","late"]:
        np.testing.assert_array_equal(cut[key],intact[key])
    assert (cut.loc[cut.same,"sensory"]==cut.loc[cut.same,"cut_sensory"]).all()
    for typ in bp.types:
        d = cut[cut.panel==typ]
        assert d.history.tolist()==list(range(8))


def test_subset_assignment():
    s = pd.read_csv("docs/49zzbv-inputs.csv")
    d = pd.read_csv("docs/49zzbv-contacts.csv")
    assert len(s)==96 and len(d)==16 and s.spikes.min()>0
    assert (s.part==(s.history//2)%2).all()
    for (typ,h),g in s.groupby(["panel","history"]):
        expected = bp.bn.subtype_roots(typ)[(h//2)%2::2]
        assert g.sort_values("stream").root.tolist()==expected
        row, = d[(d.panel==typ)&(d.history==h)].itertuples()
        assert row.sensory==g.spikes.sum() and row.minimum==g.spikes.min()
        assert row.cb==(min(row.left,row.right)>0)
        assert row.up==(min(row.upstream_left,row.upstream_right)>0)
        assert row.mn9_hit==(row.mn9>=30)


def test_closed_loop_stimulus_audit():
    import pytest
    bw = import_module("49zzbw_live")
    d = bw.load()
    assert d.groupby(["initial","switch"]).history.nunique().eq(2).all()
    frame = pd.DataFrame(dict(contact=[0,1,1,-1]*58,sugar=[0,0,1,0]*58,episode=[1,2,5,3]*58,
                              stimulus=[1,2,0,-1]*58,drive=[1200,1200,0,0]*58,off_drive=0))
    bw.audit_contacts(frame)
    for col,bad in [("stimulus",2),("off_drive",1),("drive",100)]:
        corrupt = frame.copy()
        corrupt.loc[0,col] = bad
        with pytest.raises(AssertionError):
            bw.audit_contacts(corrupt)
