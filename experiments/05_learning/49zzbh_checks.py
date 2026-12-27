"""Cross-check public route, input and voltage tables."""
from importlib import import_module

import numpy as np
import pandas as pd


def test_response_paths():
    cells = pd.read_csv("docs/49zzbf-cells.csv")
    assert cells.root_id.is_unique
    delta = cells[[f"d{i}" for i in range(8)]].to_numpy().T
    assert import_module("49zzbf_reach").passes(delta).all()
    np.testing.assert_array_equal(delta.mean(0),cells["shift"])
    paths = pd.read_csv("docs/49zzbf-paths.csv")
    assert not paths.duplicated(["source","mid","pam"]).any()
    assert paths.strong.eq((paths["first"]>=5)&(paths["last"]>=5)).all()
    table = cells.set_index("root_id")
    assert paths.source.map(table.condition).eq(paths.condition).all()
    assert paths.mid.map(table.condition).eq(paths.condition).eq(paths.passing).all()
    np.testing.assert_allclose(paths.drive,paths.source.map(table["shift"])*paths["first"])
    rank = pd.read_csv("docs/49zzbf-rank.csv")
    total = paths.query("silent and condition=='sugar'").drop_duplicates(["source","mid"]).groupby("mid").drive.sum()
    assert set(total.index)==set(rank.mid)
    np.testing.assert_allclose(total.loc[rank.mid],rank.total)


def test_net_screen():
    pairs = pd.read_csv("docs/49zzbg-pairs.csv")
    for arm in ["sugar","empty"]:
        assert (pairs["positive_"+arm]>=pairs["selected_"+arm]).all()
        assert pairs["net_"+arm].eq(pairs["selected_"+arm]+pairs["other_"+arm]).all()
    rank = pd.read_csv("docs/49zzbf-rank.csv")
    out = import_module("49zzbg_net").summarize(pairs,rank)
    pd.testing.assert_frame_equal(out,pd.read_csv("docs/49zzbg-summary.csv"))
    assert out.passed.sum()==7 and not (out.passed&out.recorded).any()


def test_relay_voltages():
    d = pd.read_csv("docs/49zzbh-windows.csv",float_precision="round_trip")
    assert len(d)==112 and (d.peak<=-45).all() and (d.error<=1e-6).all()
    assert (d.positive>=0).all() and (d.negative<=0).all()
    np.testing.assert_allclose(d.mean_v+52,d.state+d.positive+d.negative,rtol=0,atol=1e-6)
    out = import_module("49zzbh_voltage").summarize(d)
    pd.testing.assert_frame_equal(out,pd.read_csv("docs/49zzbh-summary.csv"))
    assert set(out.loc[out.primary,"cell"])=={"CB0643","SMP505"}


def test_voltage_bounds():
    d = pd.read_csv("docs/49zzbi-windows.csv")
    v = pd.read_csv("docs/49zzbh-windows.csv")
    j = d.merge(v,on=["mid","history","sugar"],validate="one_to_one")
    assert len(j)==112 and (j.first_step==-1).all()
    assert (j.timed_gap>0).all() and (j.timed_gap<=-45-j.peak+1e-6).all()
    assert (j.aligned_gap<=j.timed_gap+1e-6).all()
    t = np.arange(1,9001)*.1
    kernel = (np.exp(-t/20)-np.exp(-t/5))/3
    np.testing.assert_allclose(j.aligned_gap,7-j.initial-j.total*kernel.max())
    bound = import_module("49zzbi_ceiling").bound
    assert bound(-55,-1,np.array([100.,0.]+[0.]*200),np.full(202,-52.))[0]>=0
    assert bound(-55,-1,np.zeros(10),np.full(10,-52.))[1]==7


def test_train_bounds():
    keys = ["mid","history","sugar"]
    d = pd.read_csv("docs/49zzbj-windows.csv")
    v = pd.read_csv("docs/49zzbi-windows.csv")
    s = pd.read_csv("docs/49zzbj-sources.csv")
    j = d.merge(v,on=keys,validate="one_to_one").set_index(keys)
    assert len(j)==112 and (j.gap>0).all()
    assert (j.gap<=j.timed_gap+1e-6).all() and (j.gap>=j.aligned_gap-1e-6).all()
    totals = s.groupby(keys).peak.sum().reindex(j.index,fill_value=0)
    np.testing.assert_allclose(j.gap,7-j.initial-totals)
    best = s.loc[s.groupby(keys).peak.idxmax()].set_index(keys)
    np.testing.assert_array_equal(j.loc[best.index,"strongest"],best.source)
    np.testing.assert_allclose(j.loc[best.index,"share"],best.peak/totals.loc[best.index])
