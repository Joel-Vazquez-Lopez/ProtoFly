"""Public one-contact and dose-control checks."""
from importlib import import_module

import numpy as np
import pandas as pd

base = import_module("49zzdw_checks")
read,replay,compare = base.read,base.replay,base.compare


def test_single_contact():
    d,s = import_module("49zzfb_single").audit(**replay("fb-replay"))
    compare("fb-scores fb-summary",[d,s])
    assert not s.ties.any()
    assert set(s[s.passed].group)=={"distance_two","GNG","LAL119","CB0573"}


def test_absence():
    s = import_module("49zzfc_absence").audit(**replay("fc-replay"))
    compare("fc-scores",[s])
    assert s[s.combined].correct.sum()==64
    assert set(s[s.combined].group)=={"distance_two","GNG","LAL119","CB0573"}


def test_small_group():
    d,s = import_module("49zzfd_sources").audit(**replay("fd-replay"))
    compare("fd-counts fd-summary",[d,s])
    assert len(s)==20 and s.passed.sum()==16
    assert s.group.iloc[0]=="left_CB0480" and s.ms.iloc[0]==100
    assert s.threshold.iloc[0]==4.40625


def test_half_panel():
    s = import_module("49zzfe_halves").audit(read("fe-counts"))
    compare("fe-summary",[s])
    assert s[(s.panel=="LB3c")&(s.rule=="CB0480")].B.item()==0
    assert s[s.rule=="CB0573"].passed.all()


def test_dose_controls():
    ff = import_module("49zzff_dose")
    pd.testing.assert_frame_equal(ff.seeds(),read("ff-seeds"))
    np.testing.assert_array_equal(ff.rates("A")+ff.rates("B"),ff.rates("full"))
    np.testing.assert_array_equal(2*ff.rates("half"),ff.rates("full"))
    assert not ff.rates("omit").any()
    d,s = ff.audit(**replay("ff-replay"))
    compare("ff-trials ff-summary",[d,s])
    assert len(d)==144 and len(s)==90


def test_half_panel_routes():
    fg = import_module("49zzfg_routing")
    d,s = fg.audit(read("fg-direct"),read("fg-paths"))
    compare("fg-sources fg-summary",[d,s])
    q = s[(s.panel=="LB3c")&(s.target==fg.TARGETS[0])&(s.metric=="paths")]
    assert len(q)==4 and q.structural.all() and q.passed.all()


def test_intermediates():
    d,s = import_module("49zzfh_relays").audit(**replay("fh-replay"))
    compare("fh-routes fh-summary",[d,s])
    assert d.relay.iloc[0]==720575940630461660
    assert (d.head(3).iloc[:,-5:].sum()>.5).all()
    assert s.groupby("relay").passed.all().sum()==2


def test_reduced_relay_spikes():
    s = import_module("49zzfi_reduced").audit(**replay("fi-replay"))
    compare("fi-summary",[s])
    top = s[s.group=="720575940630461660"]
    assert len(top)==2 and top.selective.all() and top.imbalance.all() and top.fraction.min()>.7


def test_matched_relays():
    s = import_module("49zzfj_matched").audit(**replay("fj-replay"))
    compare("fj-summary",[s])
    assert s[s.group=="720575940630461660"].wins.min()==8
    assert s[s.group=="all"].imbalance.sum()==3


def test_arrival_timing():
    frames = import_module("49zzfk_timing").audit(read("fk-edges"),**replay("fk-replay"))
    compare("fk-trials fk-summary fk-leaders",frames)
    assert frames[1].query("group=='B'").wins.tolist()==[7,4]


def test_later_specificity():
    d,s = import_module("49zzfl_later").audit(**replay("fl-replay"))
    compare("fl-later fl-scores",[d,s])
    assert s.passed.all() and d.passed.sum()==7


def test_ordered_pam_paths():
    d = import_module("49zzfm_routes").audit(read("fm-nodes"),read("fm-edges"),**replay("fm-replay"))
    compare("fm-paths",[d])
    assert len(d)==146 and d.root.nunique()==52 and not d.ordered.any()
    assert (d.miss_first+d.miss_second==32).all()
