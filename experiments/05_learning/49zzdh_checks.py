"""Reproduce the timing and active-input checks from committed records."""
from importlib import import_module

import numpy as np
import pandas as pd


def table(name):
    return pd.read_csv(f"docs/49zz{name}.csv",float_precision="round_trip")


def test_event_replay_and_noise():
    dj = import_module("49zzdj_noise")
    overlap = dj.di.evaluate(table("di-events"))
    pd.testing.assert_frame_equal(overlap,table("di-overlap"))
    assert (overlap.pam_ms<overlap.cb_ms).sum()==7 and not (overlap.early>=.8).any()
    assert not (table("dh-summary").bp_pass&table("dh-summary").bs_pass).any()
    g,c,s = dj.evaluate(table("dj-events"))
    for d,name in [(g,"distances"),(c,"contacts"),(s,"summary")]:
        pd.testing.assert_frame_equal(d,table("dj-"+name))
    assert c.correct.all() and s.passed.eq(s.group=="CB0573").all()


def test_source_replay():
    dm = import_module("49zzdm_sources")
    with np.load("docs/49zzdm-replay.npz") as f:
        d,m,lead = dm.audit(**dict(f))
    pd.testing.assert_frame_equal(d,table("dm-summary"))
    pd.testing.assert_frame_equal(m,table("dm-overlap"))
    assert (m.difference<.2).all() and (lead.side==lead.target_side).all()
    assert not d.groupby(["root","start","direction"]).passed.all().any()
    assert not table("dk-summary").groupby(["root","start","direction"]).consistent.all().any()
    assert table("dl-ranks").groupby(["root","source"]).passed.all().sum()==5


def test_approach_and_component():
    dp = import_module("49zzdp_core")
    d = dp.up.dn.audit(table("dn-events"),table("dn-walks"))
    pd.testing.assert_frame_equal(d,table("dn-summary"))
    assert d.groupby("root").strong.all().sum()==10
    s = dp.up.audit(table("do-inputs"))
    pd.testing.assert_frame_equal(s,table("do-summary"))
    assert not s.dominant.any() and s.within.max()<.5
    assert dp.audit(table("dp-summary"),table("dp-members"))


def test_odour_withdrawal():
    dq = import_module("49zzdq_withdrawal")
    d = table("dq-bins")
    s = dq.audit(d,table("dq-controls"))
    pd.testing.assert_frame_equal(s,table("dq-summary"))
    assert s[s.group.isin(map(str,dq.dn.targets()[:4]))].persistent.all()
    assert d[(d.group=="olfactory")&(d.arm=="off")][dq.BINS[1:]].to_numpy().sum()==0


def test_sensory_and_walking_controls():
    dr = import_module("49zzdr_refractory")
    d = dr.audit(table("ds-bins"),table("ds-controls"))
    pd.testing.assert_frame_equal(d,table("ds-summary"))
    assert d[d.group.isin(map(str,dr.dq.dn.targets()[:4]))].persistent.all()
    assert d.dependent.eq(d.group.eq("bpn")&d.arm.str.startswith("no-walk")).all()


def test_cold_and_late_component():
    dt = import_module("49zzdt_cold")
    d = dt.audit(table("dt-bins"),table("dt-controls"))
    pd.testing.assert_frame_equal(d,table("dt-summary"))
    assert d[d.group.isin(map(str,dt.dr.dq.dn.targets()[:4]))].persistent.all()
    assert not d.dependent.any()
    with np.load("docs/49zzdu-replay.npz") as f:
        summary,members,ranks = import_module("49zzdu_latecore").evaluate(**dict(f))
    for k,g in [("summary",summary),("members",members),("ranks",ranks)]:
        pd.testing.assert_frame_equal(g,table("du-"+k))
    assert summary[summary.cutoff==.5]["size"].eq(1620).all()
    assert summary[summary.cutoff==.9]["size"].eq(0).all()


def test_recurrent_interruption():
    dv = import_module("49zzdv_interrupt")
    s = dv.audit(table("dv-bins"),table("dv-edges"))
    pd.testing.assert_frame_equal(s,table("dv-summary"))
    primary = s[s.group.isin([*map(str,dv.dr.dq.dn.targets()[:4]),"pam","rest"])]
    assert len(primary)==12 and primary.passed.all() and primary.recovered.all()
    assert s[s.group=="all_pam"].cut.sum()==0
