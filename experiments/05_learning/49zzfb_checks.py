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


def test_bilateral_signed_routes():
    d,s = import_module("49zzfn_signed").audit(read("fn-nodes"),read("fn-edges"),**replay("fn-replay"))
    compare("fn-paths fn-summary",[d,s])
    assert len(d)==703 and d.root.nunique()==102 and not d.candidate.any()
    assert d.query("fail==2").silent.sum()==9


def test_silent_convergence():
    s,l = import_module("49zzfo_convergence").audit(read("fo-nodes"),read("fo-edges"),**replay("fo-replay"))
    compare("fo-summary fo-leaders",[s,l])
    assert not s.query("group=='total'").passed.any()
    assert s.query("cell=='CB0631' and ms==1000 and group in ['left','right']").passed.sum()==2


def test_cb0631_windows():
    s = import_module("49zzfp_windows").audit(**replay("fp-replay"))
    compare("fp-summary",[s])
    assert s[s.selected].group.tolist()==["bin8"]
    assert s[s.co&s.cs].group.tolist()==["trio"]


def test_matched_pam_endpoints():
    frames = import_module("49zzfq_endpoints").audit(read("fn-nodes"),**replay("fn-replay"))
    compare("fq-scores fq-activity fq-pairs",frames)
    d,s,p = frames
    assert not (d.increase|d.decrease).any()
    assert s.spikes.sum()==2*p.common.sum()+p.only_c.sum()+p.only_d.sum()
    assert not p.identical.any()


def test_cross_subset_transfer():
    s,d = import_module("49zzfr_transfer").audit(read("fn-nodes"),**replay("fn-replay"))
    compare("fr-summary fr-scores",[s,d])
    assert s.passed.tolist()==[False,False,False,True]
    assert s.p.iloc[-1]==2/65536


def test_silence_partition():
    d,s,metrics = import_module("49zzfs_silence").audit(**replay("fs-replay"))
    compare("fs-cells fs-summary",[d,s])
    gold = replay("fs-metrics")
    for key,x in metrics.items():
        np.testing.assert_allclose(x,gold[key],atol=1e-8)
    assert d.silent.sum()==299 and not d.cross_selective.any()


def test_baseline_contrasts():
    ft = import_module("49zzft_baseline")
    d,s = ft.audit(**replay("fs-metrics"))
    compare("ft-scores ft-overlap",[d,s])
    assert not d.strict.any()
    direction,p = ft.contrast(np.ones((16,1)),True)
    assert direction[0]==1 and p[0]==2/65536


def test_persistent_silence():
    d,n,s = import_module("49zzfu_missing").audit(**replay("fu-replay"))
    compare("fu-cells fu-sources fu-activity",[d,n,s])
    assert d.persistent.sum()==104 and n.eligible.sum()==377


def test_upstream_peaks():
    n,s,peaks = import_module("49zzfv_upstream").audit(read("fv-edges"),**replay("fv-replay"))
    compare("fv-sources fv-summary",[n,s])
    np.testing.assert_allclose(peaks,replay("fv-metrics")["peaks"],atol=1e-8)
    assert n.signed_peak.max()<7 and n.positive_reliable.sum()==48


def test_threshold_bounds():
    fw = import_module("49zzfw_separation")
    d,p = fw.audit(**replay("fv-metrics"))
    compare("fw-bounds fw-targets",[d,p])
    assert d[d.possible].group.tolist()==["full"]
    assert not fw.bounds(np.ones((6,8,1)),np.ones((64,1)))[2].any()


def test_population_transfer():
    s,d = import_module("49zzfx_population").audit(**replay("fx-replay"))
    compare("fx-summary fx-scores",[s,d])
    assert s.groupby("rule").passed.all().to_dict()==dict(CB0573=False,late=True,positive=False,signed=False)


def test_pam_wiring():
    fy = import_module("49zzfy_wiring")
    s = fy.audit(read("fy-plastic"),read("fy-edges"))
    compare("fy-coverage",[s])
    assert s.query("scope=='active'").shared.sum()==90
    assert (fy.traces()[2]>0).sum()==127


def test_update_spread():
    s = import_module("49zzfz_spread").audit()
    compare("fz-spread",[s])
    assert (s.pairs==s.down+s.up).all() and (s.pairs==s.outside_shared).all()


def test_active_footprint():
    r,d = import_module("49zzga_footprint").audit()
    compare("ga-drive ga-choices",[r,d])
    assert not r.query("mask=='shared'").active.any()
    assert d.agreement.tolist()==[156,102,72,156,72]


def test_pam_target_coverage():
    d,s,g = import_module("49zzgb_targets").audit(**replay("gb-replay"))
    compare("gb-targets gb-coverage gb-order",[d,s,g])
    assert not g.spikes.any() and min(g.left.iloc[1],g.right.iloc[1])>.8


def test_pam_bottlenecks():
    d,s = import_module("49zzgc_bottleneck").audit()
    compare("gc-inputs gc-volley",[d,s])
    assert s.volleys.tolist()==[7,2] and not d.spikes.any()


def test_pam_relay_boundary():
    q,s,g = import_module("49zzgd_boundary").audit(read("gd-edges"),**replay("gd-replay"))
    compare("gd-scores gd-relays gd-leaders",[q,s,g])
    assert q.up.sum()==3 and not s.net_up.any() and len(g)==1


def test_terminal_mechanism():
    s = import_module("49zzge_mechanism").audit(read("ge-labels"))
    compare("ge-summary",[s])
    assert not (s.coverage&s.gate).any()
    assert s[s.gate].prefix.tolist()==["CB0573"]


def test_restricted_reference():
    s,d = import_module("49zzgf_restriction").audit()
    compare("gf-summary gf-trials",[s,d])
    assert s.passed.all() and (s.agree==148).all()


def test_restricted_live():
    z,t,g = import_module("49zzgg_compare").compare()
    compare("gg-comparison gg-triples",[z,t])
    assert all(g.values()) and not z.choice_change.any() and not z.contact_change.any()
    assert z.kc_changed.max()>0 and z.mbon_changed.max()>0


def test_complement_live():
    z,t,g = import_module("49zzgh_control").audit()
    compare("gh-comparison gh-triples",[z,t])
    assert not g["retention"] and g["perfect_taste"]
    assert z.choice_change.sum()==71 and z.miss.sum()==76


def test_complement_first_split():
    r,q,s = import_module("49zzgi_divergence").audit()
    r["feature"] = r.feature.astype("int64")
    compare("gi-ranks gi-trials gi-summary",[r,q,s])
    assert r.feature.iloc[0]==720575940628783363
    assert (q.query("stage=='split'").restore_leader>0).sum()==7


def test_independent_restriction():
    z,s,t = import_module("49zzgj_fresh").audit()
    compare("gj-terms gj-summary gj-triples",[z,s,t])
    assert s.behavior.all() and s.retention.all() and s.direction.all()
    assert not s.dependence.any() and s.triples_without.iloc[0]==10


def test_single_target_freeze():
    z,t,s = import_module("49zzgk_freeze").audit()
    compare("gk-comparison gk-triples gk-summary",[z,t,s])
    assert s.intact.all() and s.contribution.all() and not s.retention.any()
    live = import_module("49zzgg_live")
    assert set(live.selected())-set(live.selected(False,True))=={live.LEADER}
    assert (read("fy-plastic").mbon==live.LEADER).sum()==673


def test_matched_first_changes():
    r,s = import_module("49zzgl_first").audit()
    compare("gl-events gl-summary",[r,s])
    assert r.earliest.sum()==7 and s.restored.tolist()==[7,2,5]


def test_peer_freeze():
    gm = import_module("49zzgm_peer")
    z,t,h,s = gm.audit()
    compare("gm-comparison gm-triples gm-histories gm-summary",[z,t,h,s])
    assert set(gm.live.selected())-set(gm.live.selected(freeze_peer=True))=={gm.live.PEER}
    assert (read("fy-plastic").mbon==gm.live.PEER).sum()==682
    assert gm.sign_test(np.ones(8))==2/256 and gm.sign_test(np.zeros(8))==1
    assert s.p.iloc[0]==40/256 and s.intact.all() and not s.supported.any()


def test_peer_reader_controls():
    s,f = import_module("49zzgn_coefficients").audit()
    compare("gn-summary gn-first",[s,f])
    assert s[s["mode"]=="equal"].triples.tolist()==[16,10,14]
    assert len(f)==9 and f.success.all()


def test_joint_freeze():
    z,t,h,s = import_module("49zzgo_joint").audit()
    compare("go-comparison go-triples go-histories go-summary",[z,t,h,s])
    assert h.interaction.sum()==1 and s.descriptive.all() and not s.supported.any()
    assert z[z.offset>=2].new_error.sum()==10


def test_matched_memory():
    z,s = import_module("49zzgp_early").audit()
    compare("gp-margins gp-summary",[z,s])
    assert z.new_miss.sum()==3 and s.hits.tolist()==[5,8,8,8,4]


def test_independent_first_update():
    z,s = import_module("49zzgq_onestep").audit(**replay("gq-replay"))
    compare("gq-trials gq-summary",[z,s])
    assert z[["gj","gk","gm","go"]].sum().tolist()==[16,14,14,13]
    assert s.intact.all() and not s.replicated.any()


def test_fresh_margins():
    s,z = import_module("49zzgr_margins").audit(**replay("gq-replay"))
    compare("gr-summary gr-terms",[s,z])
    assert s.passed.tolist()==[False,False,True,False,False]
    assert (z.restored>0).all()


def test_pair_only_first_choice():
    gs = import_module("49zzgs_pair")
    d,s,g = gs.audit(**replay("gs-replay"))
    compare("gs-trials gs-summary gs-gates",[d,s,g])
    assert s.hits.tolist()==[16,15,14,9] and g.joint.tolist()==[False,True]
    assert gs.sign_p(np.ones(16))==2/65536


def test_pair_live():
    z,t,h,s = import_module("49zzgt_reversals").audit()
    compare("gt-comparison gt-triples gt-histories gt-gates",[z,t,h,s])
    assert len(z)==156 and len(h)==8
    assert h.pair.sum()==t[t.offset>=2].joint.sum()
    assert h.pair.sum()==15 and h.ten.sum()==5
    assert s.superior.all() and not s.stable.any() and not s.behavior.any()


def test_pair_losses():
    r,s = import_module("49zzgu_losses").audit()
    compare("gu-events gu-summary",[r,s])
    assert not s.priority.any() and r.trace_changes.min()>0


def test_mbon_only_replay():
    f,s,c = import_module("49zzgv_reader").audit()
    compare("gv-first gv-summary gv-changes",[f,s,c])
    assert s.triples.tolist()==[16,15,5,11,6,4]
    assert s.passed.tolist()==[True,False,False,False,False,False]


def test_pair_pam_inputs():
    d,s = import_module("49zzgw_pam").audit()
    compare("gw-partners gw-summary",[d,s])
    assert s.shared.sum()==53 and not s.firing.any()
    assert d.loc[d.leader,"input_total"].tolist()==[106,106]


def test_common_pam_arrivals():
    s,g = import_module("49zzgx_arrivals").audit()
    compare("gx-inputs gx-threshold",[s,g])
    assert (s.maximum>0).sum()==3 and not g.hits.any()
    assert not s[["increase","decrease"]].any().any()


def test_lhad_inputs():
    s,g,q = import_module("49zzgy_lhad").audit(read("gy-edges"),**replay("gy-replay"))
    compare("gy-sources gy-summary gy-contacts",[s,g,q])
    assert (s.active>0).sum()==10 and (q.output>0).sum()==106
    assert not g[["increase","decrease"]].any().any()


def test_pair_upstream_screens():
    for key,module,n,active,passing in [
        ("gz","upstream",2467,971,0),("ha","partners",348,34,0),
        ("hb","relays",10182,2242,0),("hc","silent",14647,2364,3)
    ]:
        mod = import_module("49zz"+key+"_"+module)
        s,g = mod.audit(read(key+"-edges"),**replay(key+"-replay"))
        compare(key+"-sources "+key+"-summary",[s,g])
        assert len(s)==n and (s.active>0).sum()==active
        assert s.increase.sum()==passing and not s.decrease.any()
        assert not g[g.measure=="net"][["increase","decrease"]].any().any()
    compare("hc-routes",[mod.routes(s,g)])


def test_cb0631_first_crossings():
    s,d,g = import_module("49zzhd_gain").audit(**replay("hd-replay"))
    compare("hd-summary hd-contacts hd-gates",[s,d,g])
    assert g.feasible.all() and g.hits.item()==47 and not g.false_alarms.any()
    assert s.trio_wins.sum()==64 and s.net_wins.sum()==51


def test_frozen_gain_transfer():
    d,s = import_module("49zzhe_transfer").audit(**replay("he-replay"))
    compare("he-trials he-summary",[d,s])
    assert s.passed.equals(s.gain>1) and s.hits.sum()==32 and not s.false_alarms.any()


def test_pam11_bound():
    d,s = import_module("49zzhf_pam11").audit(**replay("hf-replay"))
    compare("hf-contacts hf-summary",[d,s])
    assert s.upper_bound.max()<3.32 and not s.hits.any()


def test_cb0631_convergence():
    d,s = import_module("49zzhg_convergence").audit(**replay("hg-replay"))
    compare("hg-contacts hg-summary",[d,s])
    assert not d.new.any() and s.bound.max()<4 and not s.passed.any()


def test_pam_timing_ceiling():
    s,d,c = import_module("49zzhh_headroom").audit()
    compare("hh-summary hh-contacts hh-candidates",[s,d,c])
    assert len(d)==17*112 and d.budget.max()<4
    assert (s.active_bound>7).sum()==3 and (s.wired_bound>7).sum()==15
    assert not s.possible.any() and (s.combined<4).all()
