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
