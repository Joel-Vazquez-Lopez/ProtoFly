"""Public checks for the 49-candidate trace and weighted contact rules."""
from importlib import import_module

import numpy as np

base = import_module("49zzdw_checks")
read,replay,compare = base.read,base.replay,base.compare


def test_candidate_inputs():
    s,v = import_module("49zzhi_candidates").audit(**replay("hi-replay"))
    compare("hi-sources",[s])
    np.testing.assert_allclose(v,replay("hi-metrics")["values"],atol=1e-8)
    assert s.stage.value_counts().to_dict()==dict(no_arrival=18,count=10,timing=13,inhibition=8)
    assert s.positive_reliable.sum()==5 and not s.positive_selective.any()


def test_candidate_delivery():
    d,s,m = import_module("49zzhj_delivery").audit(**replay("hj-replay"))
    compare("hj-links hj-summary",[d,s])
    for key,v in replay("hj-metrics").items():
        np.testing.assert_allclose(m[key],v,atol=1e-8)
    assert d.hits.sum()==0 and d.lost_reward.sum()==3
    assert s[s["mode"]=="combined"].hits.sum()==1


def test_partial_inhibition():
    s,d,g,limits = import_module("49zzhk_inhibition").audit()
    compare("hk-sources hk-contacts hk-summary",[s,d,g])
    np.testing.assert_allclose(limits,replay("hk-limits")["bounds"],atol=1e-8)
    assert not s.possible.any() and g.hits.tolist()==[1,1]
    assert d[d.before>7].trial.tolist()==[73]


def test_alignment():
    d,s,g = import_module("49zzhl_overlap").audit()
    compare("hl-contacts hl-summary hl-bounds",[d,s,g])
    assert s.hits.tolist()==[1,2] and g.hits.tolist()==[46,46]


def test_unscaled_integral():
    d,g = import_module("49zzhm_integral").audit()
    compare("hm-trials hm-summary",[d,g])
    assert d.trio_hit.equals(d.reward) and d.reward.sum()==80


def test_three_source_subsets():
    d,s,g = import_module("49zzhn_removals").audit()
    compare("hn-trials hn-groups hn-summary",[d,s,g])
    assert g.errors.tolist()==[4,2,6,0,0,0,0]


def test_fresh_trio():
    d,g,s = import_module("49zzho_score").audit(**replay("ho-replay"))
    compare("ho-trials ho-groups ho-summary",[d,g,s])
    assert s.hits.tolist()==[45,64,53,64,58,64,60,64,57,63]
    assert not s.errors.any() and s.passed.equals(s.ms==1000)


def test_independent_trio_walks():
    d,q,s = import_module("49zzhp_score").audit(**replay("hp-replay"))
    compare("hp-walks hp-choices hp-gates",[d,q,s])
    assert s.behavior.all() and s.supported.all()
    assert q[["learned","zero","reversed"]].sum().tolist()==[16,7,0]
    assert (d.chosen==d.contact).all() and q.received.sum()==13


def test_opposite_physical_taste():
    d,q,a,g = import_module("49zzhq_opposite").audit(**replay("hq-replay"))
    compare("hq-walks hq-choices hq-paired hq-gates",[d,q,a,g])
    assert g.passed.all() and a.both.all() and a.received.sum()==3
    assert q[["learned","zero","reversed"]].sum().tolist()==[16,9,0]


def test_long_trio_histories():
    d,a,g = import_module("49zzhr_score").audit(**replay("hr-replay"))
    compare("hr-walks hr-events hr-gates",[d,a,g])
    assert g.passed.all() and d.correct.sum()==156
    assert a.groupby("kind").late.sum().to_dict()=={"omit":16,"switch":15}
    assert (d.trio==d.received).all() and (d.event=="omit").sum()==16


def test_post_switch_omission():
    d,p,g = import_module("49zzhs_score").audit(**replay("hs-replay"))
    compare("hs-walks hs-paired hs-gates",[d,p,g])
    assert not g.passed.any() and g.losses.item()==8 and g.p.item()==2/256
    assert p.groupby("offset").omission.sum().tolist()==[8,0,8,7]


def test_omission_memory_controls():
    d,s = import_module("49zzht_memory").audit(**replay("ht-replay"))
    compare("ht-decisions ht-summary",[d,s])
    assert s.hits.tolist()==[8,0,8,8] and not s.ties.any()


def test_taste_presence():
    d,s,g = import_module("49zzhu_presence").audit()
    compare("hu-contacts hu-groups hu-gates",[d,s,g])
    assert g.passed.all() and g.stimulated.item()==256 and g.three_way.item()==144


def test_neutral_update():
    d,p,g = import_module("49zzhv_score").audit(**replay("hv-replay"))
    compare("hv-walks hv-events hv-gates",[d,p,g])
    assert g.passed.all() and g.improved.all() and g.p.item()==2/256
    assert p.returned.sum()==15 and not p.old.any() and p.late.all()
    assert d.taste_ok.all() and d.correct.sum()==117


def test_speed_controls():
    d,g = import_module("49zzhw_speed").audit(**replay("hw-replay"))
    compare("hw-choices hw-gates",[d,g])
    assert len(d)==51 and d.new.all() and g.passed.all()
    assert g.gain.item()==14 and g.p.item()==2/256


def test_fast_switch_walks():
    d,p,g = import_module("49zzhx_score").audit(**replay("hx-replay"))
    compare("hx-walks hx-events hx-gates",[d,p,g])
    assert g.passed.all() and g.improved.all() and g.p.item()==2/256
    assert p.throughout.all() and not p.old.any() and p.joint.all()
    assert d.taste_ok.all() and d.correct.sum()==137


def test_two_choice_reference():
    z,s,r = import_module("49zzhy_benchmark").audit()
    compare("hy-transitions hy-summary hy-errors",[z,s,r])
    assert s.reference_ok.sum()==136 and s.actual_ok.sum()==134
    assert z.different.sum()==2 and (r.without_ten>0).all()
