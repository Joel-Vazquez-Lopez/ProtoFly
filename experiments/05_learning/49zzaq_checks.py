"""Public checks for the historical projection and taste-relay input accounting."""
from importlib import import_module

import numpy as np
import pandas as pd


def test_projection():
    m = import_module("49zzaq_invariance")
    lock,table,details,ok = m.fit()
    assert not ok
    np.testing.assert_allclose(lock.delta @ lock.projected,0.,atol=1e-10)
    assert lock.loc[lock.side=="left","projected"].eq(0).all()
    pd.testing.assert_frame_equal(lock,pd.read_csv(m.LOCK))
    pd.testing.assert_frame_equal(table,pd.read_csv("docs/49zzaq-history.csv"))
    pd.testing.assert_frame_equal(details,pd.read_csv("docs/49zzaq-cells.csv"))
    for tag in ["49zzw","49zzam"]:
        _,df,passed = m.balanced(tag,lock)
        assert not passed
        pd.testing.assert_frame_equal(df.rename_axis("row"),pd.read_csv(f"docs/49zzaq-{tag}.csv",index_col="row"))
    swapped,_,passed = m.swapped(lock)
    assert not passed
    pd.testing.assert_frame_equal(swapped.rename_axis("row"),pd.read_csv("docs/49zzaq-layout.csv",index_col="row"))


def test_relay_inputs():
    m = import_module("49zzar_relays")
    data = pd.read_csv("docs/49zzar-pairs.csv")
    assert len(data)==72
    result = m.summary(data)
    pd.testing.assert_frame_equal(result,pd.read_csv("docs/49zzar-summary.csv"))
    nodes = pd.read_csv("docs/49zzai-nodes.csv",index_col="root_id")
    means = data.groupby("root")[["empty","sugar"]].mean()
    np.testing.assert_allclose(means,nodes.loc[means.index,["empty","sugar"]])
    assert (result.net_ok & result.silent).sum()==6


def test_matched_taste_and_transfer():
    live = import_module("49zzap_live")
    df = pd.read_csv("docs/49zzap-results.csv",float_precision="round_trip")
    paths = pd.read_csv("docs/49zzap-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzap-replay.npz") as a:
        live.audit(df,paths,dict(a))
    assert len(df)==232 and len(df)-df.shared.sum()//2==129
    expected = pd.read_csv("docs/49zzap-summary.csv")
    for policy,g in df.groupby("policy"):
        observed = (g.left>0)&(g.right>0) if policy else g.mn9>=30
        np.testing.assert_array_equal(observed,g.detected)
        np.testing.assert_array_equal(g.delivered,(g.contact==g.sugar)&(g.episode!=5))
        pairs,s,gates = live.balanced.metrics(g.reset_index(drop=True))
        pd.testing.assert_frame_equal(pairs.rename_axis(columns=None),pd.read_csv(f"docs/49zzap-pairs-{policy}.csv"))
        ref = expected.iloc[policy]
        assert all(gates.values())==ref.passed
        assert (s.acq.sum(),s["return"].sum(),s.late.sum())==(ref.acq,ref.returns,ref.late)
    projection = import_module("49zzaq_invariance")
    _,out,ok = projection.balanced("49zzap",pd.read_csv(projection.LOCK,float_precision="round_trip"))
    assert not ok
    pd.testing.assert_frame_equal(out.rename_axis("row"),pd.read_csv("docs/49zzaq-49zzap.csv",index_col="row"))


def test_relay_voltages():
    mod = import_module("49zzas_voltage")
    data = pd.read_csv("docs/49zzas-voltage.csv")
    assert len(data)==144
    np.testing.assert_allclose(data.peak_mv+data.gap,-45,atol=1e-10)
    spikes = data.pivot(index=["root","history"],columns="sugar",values="spikes")
    ref = pd.read_csv("docs/49zzar-pairs.csv").sort_values(["root","history"])
    np.testing.assert_array_equal(spikes,ref[["empty","sugar"]])
    pd.testing.assert_frame_equal(mod.summary(data),pd.read_csv("docs/49zzas-summary.csv"))


def test_return_swap():
    mod = import_module("49zzat_return")
    df = mod.records()
    with np.load("docs/49zzap-replay.npz") as a, np.load("docs/49zzat-counts.npz") as b:
        out = mod.compare(a["diag"][df.index,:,1:],b["swapped"])
    pd.testing.assert_frame_equal(out.rename_axis("row"),pd.read_csv("docs/49zzat-results.csv",index_col="row"))


def test_approach_voltage():
    data = pd.read_csv("docs/49zzau-pairs.csv")
    out = import_module("49zzau_baseline").summary(data)
    pd.testing.assert_frame_equal(out,pd.read_csv("docs/49zzau-summary.csv"))
    late = pd.read_csv("docs/49zzas-voltage.csv")
    ref = late.pivot(index=["root","history"],columns="sugar",values="mean_mv")
    np.testing.assert_allclose(data.sort_values(["root","history"])[["empty","sugar"]],ref,atol=1e-10)
