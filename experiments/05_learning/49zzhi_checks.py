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
