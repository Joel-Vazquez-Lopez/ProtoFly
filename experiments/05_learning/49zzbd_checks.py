"""Public verification of 49zzbd counts and distinct reach."""
from importlib import import_module

import numpy as np
import pandas as pd


def test_reach():
    d = pd.read_csv("docs/49zzbd-inputs.csv")
    links = pd.read_csv("docs/49zzbc-links.csv").query("category=='opposed'")
    targets = pd.read_csv("docs/49zzbc-targets.csv").set_index("root")
    assert set(d.source)==set(links.source) and d.source.nunique()==240
    assert not d.duplicated(["source","input_root"]).any()
    assert d.groupby("source").largest.sum().eq(1).all()
    assert d.loc[d.largest,"sugar_mean"].eq(d.groupby("source").sugar_mean.transform("max")[d.largest]).all()
    assert d.dominant.eq(d.sugar_wins>=7).all()
    assert d.empty_dominant.eq(d.empty_wins>=7).all()
    np.testing.assert_allclose(d.groupby("source")[["empty_share","sugar_share"]].sum(),1.)
    ranked = import_module("49zzbd_convergence").reach(d,links,targets)
    pd.testing.assert_frame_equal(ranked,pd.read_csv("docs/49zzbd-reach.csv"))
    assert ranked.sources.eq(ranked.left_sources+ranked.right_sources).all()
    assert ranked.targets.eq(ranked.left_targets+ranked.right_targets).all()
    assert ranked[(ranked.sources>=24)&(ranked.targets>=14)].label.tolist()==["APL","APL"]


def test_effects():
    e = pd.read_csv("docs/49zzbd-effects.csv")
    assert len(e)==1920 and not e.duplicated(["source","history"]).any()
    earlier = pd.read_csv("docs/49zzbc-inputs.csv").set_index(["source","history"]).loc[e.set_index(["source","history"]).index]
    np.testing.assert_array_equal(e.sugar_net,earlier.net)
    np.testing.assert_array_equal(e.sugar_negative,earlier.positive-earlier.net)
    d = pd.read_csv("docs/49zzbd-inputs.csv")
    first = pd.read_csv("docs/49zzbd-reach.csv").input_root.iloc[0]
    subset = d[d.input_root==first].set_index("source")
    for arm in ["sugar","empty"]:
        net,amount,total,after = (e[arm+"_"+k] for k in ["net","removed","negative","after"])
        np.testing.assert_array_equal(net+amount,after)
        np.testing.assert_allclose(total.groupby(e.source).mean(),d.groupby("source")[arm+"_mean"].sum())
        np.testing.assert_allclose(amount.groupby(e.source).mean(),subset[arm+"_mean"].reindex(sorted(e.source.unique()),fill_value=0))
        votes = ((total>0)&(amount*2>=total)).groupby(e.source).sum()
        np.testing.assert_array_equal(votes.loc[subset.index],subset[arm+"_wins"])
