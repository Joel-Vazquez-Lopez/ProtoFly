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
