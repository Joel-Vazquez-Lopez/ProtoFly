"""Audit live reader comparisons, cross-scores and proxy calibration."""
from importlib import import_module

import numpy as np
import pandas as pd


def verify_live(tag,mod):
    d = pd.read_csv(f"docs/49zz{tag}-results.csv",float_precision="round_trip")
    paths = pd.read_csv(f"docs/49zz{tag}-paths.csv",float_precision="round_trip")
    mod.bw.audit_contacts(d)
    with np.load(f"docs/49zz{tag}-replay.npz") as a:
        mod.bw.paired.audit(d,paths,dict(a),mod.load,mod.reconstruct)
    assert d.detected.eq((d.left>0)&(d.right>0)).all()
    assert d.taste_ok.eq((d.contact>=0)&(d.detected==d.delivered)).all()
    summary = pd.read_csv(f"docs/49zz{tag}-summary.csv").set_index("policy")
    for policy,g in d.groupby("policy"):
        pairs,s,gates = mod.bw.paired.balanced.metrics(g.reset_index(drop=True))
        pd.testing.assert_frame_equal(pairs.rename_axis(columns=None),pd.read_csv(f"docs/49zz{tag}-pairs-{policy}.csv"))
        ref = summary.loc[policy]
        assert ref.passed==all(gates.values())
        assert (ref.acq,ref.returns,ref.late,ref.errors)==(s.acq.sum(),s["return"].sum(),s.late.sum(),(~g.taste_ok).sum())


def test_reference_control():
    verify_live("ce",import_module("49zzce_control"))
    cf = import_module("49zzcf_advantage")
    d = cf.evaluate()
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/49zzcf-cross.csv"))
    assert d.shared.all() and d.same_after.all()
    g = d[d.scored&(d.policy==0)]
    assert len(g)==72 and g.gain.sum()==8 and g.cost.sum()==0


def test_proxy_coefficients():
    cg = import_module("49zzcg_proxy")
    ch = import_module("49zzch_live")
    side = pd.read_csv(cg.SIDES)
    lock = pd.read_csv(cg.LOCK,float_precision="round_trip")
    pd.testing.assert_frame_equal(cg.fit(side.side.to_numpy()),lock,rtol=1e-10,atol=1e-12)
    model = ch.Proxy(side.root_id.to_numpy(),pd.read_csv("docs/49zzg-cells.csv").root.to_numpy())
    rows = []
    for tag,policy in [("bw",1),("ce",0)]:
        d,r = cg.evaluate(tag,policy,lock.beta.to_numpy(),side.side.to_numpy())
        rows.extend(r)
        with np.load(f"docs/49zz{tag}-replay.npz") as a:
            obs,counts = a["obs"][d.index],a["diag"][d.index,:,1:]
        scores = np.array([[model.score(k,m) for k,m in zip(x,y)] for x,y in zip(obs,counts)])
        np.testing.assert_allclose((scores[:,0]-scores[:,1])*(1-2*d.target_order),d.margin,atol=1e-10)
    ref = pd.read_csv("docs/49zzcg-summary.csv")
    pd.testing.assert_frame_equal(pd.DataFrame(rows,columns=ref.columns),ref)
    ch.load()


def test_live_spike_proxy():
    verify_live("ch",import_module("49zzch_live"))
    d = pd.read_csv("docs/49zzch-summary.csv")
    assert d.passed.all() and d.late.tolist()==[16,16]
    assert d.acq.tolist()==[22,24] and d.returns.tolist()==[7,8]


def test_independent_proxy():
    ci = import_module("49zzci_repeat")
    from types import SimpleNamespace
    verify_live("ci",SimpleNamespace(load=ci.load,bw=ci.ch.bw,reconstruct=ci.ch.reconstruct))
    d = pd.read_csv("docs/49zzci-summary.csv")
    assert d.passed.all() and d.late.tolist()==[13,16]
    assert d.acq.tolist()==[22,24] and d.returns.tolist()==[8,7]


def test_second_reversal():
    ck = import_module("49zzck_memory")
    d,_ = ck.inputs()
    assert len(d)==8 and d.correct.all()
    p = pd.read_csv("docs/49zzcj-pairs.csv")
    assert p.stay.all() and p.paired.eq(p.offset>=2).all()


def test_matched_updates_and_contributions():
    s,f = import_module("49zzcl_contributions").evaluate()
    pd.testing.assert_frame_equal(s,pd.read_csv("docs/49zzcl-summary.csv"))
    pd.testing.assert_frame_equal(f,pd.read_csv("docs/49zzcl-features.csv",dtype={"feature":str}))
    both = s[s.initial==-1].set_index("group")
    assert both.loc["MBON","alone"]==7 and both.loc["MBON07_right","alone"]==6
    assert (both.removed>=2).all()


def test_omission_tradeoff():
    d = import_module("49zzcm_omission").evaluate()
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/49zzcm-events.csv"))
    assert d.eligible.all()
    assert d[d.event=="omission"].actual.sum()==15
    for tag in ["ch","ci"]:
        g = d[d.tag==tag]
        assert pd.crosstab(g.contact,g.target).max(axis=1).sum()==8


def test_matched_hidden_omission():
    cn = import_module("49zzcn_hidden")
    d = pd.read_csv("docs/49zzcn-results.csv",float_precision="round_trip")
    p = pd.read_csv("docs/49zzcn-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzcn-replay.npz") as f:
        assert all(cn.audit(d,p,dict(f)).values())
    assert d.correct.all() and d.taste_ok.all()


def test_delayed_choices():
    cq = import_module("49zzcq_correction")
    with np.load("docs/49zzcq-replay.npz") as f:
        d,passed = cq.audit(dict(f))
    assert passed and d.contact.tolist()==[1,0,1,0]
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/49zzcq-results.csv"))
    _,summary = cq.cp.evaluate()
    pd.testing.assert_frame_equal(summary,pd.read_csv("docs/49zzcp-traces.csv"))


def test_contact_count_audit():
    d = import_module("49zzcr_counts").evaluate()
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/49zzcr-counts.csv"))
    assert d.fp1.sum()==2 and d.fp2.sum()==d.fn2.sum()==0
    co = import_module("49zzco_fresh")
    assert set(co.load().seed).isdisjoint(co.load(two=True).seed)


def test_prospective_two_spike():
    co = import_module("49zzco_fresh")
    d = pd.read_csv("docs/49zzcs-results.csv",float_precision="round_trip")
    p = pd.read_csv("docs/49zzcs-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzcs-replay.npz") as f:
        triples,gates,matched = co.audit(d,p,dict(f),two=True)
    pd.testing.assert_frame_equal(triples,pd.read_csv("docs/49zzcs-triples.csv"))
    assert all(gates.values()) and matched==8 and triples.joint.sum()==16
    assert ((d.left>0)&(d.right>0)).eq(d.stimulus==1).all()


def test_pam_groups_and_inputs():
    s = import_module("49zzct_pam").evaluate()
    pd.testing.assert_frame_equal(s,pd.read_csv("docs/49zzct-groups.csv"))
    assert not s.passed.any()
    g = import_module("49zzcu_drive").audit(pd.read_csv("docs/49zzcu-inputs.csv"))
    pd.testing.assert_frame_equal(g,pd.read_csv("docs/49zzcu-summary.csv"))
    assert not g.passed.any()


def test_detector_targets_and_competition():
    d = pd.read_csv("docs/49zzcv-targets.csv")
    g = import_module("49zzcv_targets").score(d)
    pd.testing.assert_frame_equal(d,g)
    assert g[g.pass_both].target.nunique()==41 and not g[g.route].pass_both.any()
    assert g[g.route].target.unique().tolist()==[720575940638663221]
    w = import_module("49zzcw_cb0631").audit(pd.read_csv("docs/49zzcw-inputs.csv"))
    assert w.passed.eq(w.key=="cb").all()
    s = import_module("49zzcx_competition").audit(pd.read_csv("docs/49zzcx-sources.csv"))
    pd.testing.assert_frame_equal(s,pd.read_csv("docs/49zzcx-summary.csv"))
    assert s.LB3c_share.max()<.5


def test_silent_relay_voltages():
    with np.load("docs/49zzcy-replay.npz") as f:
        d = import_module("49zzcy_voltage").audit(dict(f))
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/49zzcy-results.csv"))
    late = d[d.window=="late"]
    assert not late.response.any() and not late.near.any()
    assert late[late.cell=="CB0631"].n.tolist()==[6,6]


def test_timed_relay_and_exclusion():
    d,s = import_module("49zzda_exclusion").evaluate()
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/49zzda-windows.csv"))
    pd.testing.assert_frame_equal(s,pd.read_csv("docs/49zzda-summary.csv"))
    assert s.contrast.all() and not s.near.any()


def test_cb0631_ceiling():
    d,s = import_module("49zzdb_ceiling").evaluate()
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/49zzdb-windows.csv"))
    pd.testing.assert_frame_equal(s,pd.read_csv("docs/49zzdb-summary.csv"))
    assert not s.passed.any() and not d[d.condition=="no_lh"].crossed.any()


def test_longer_detector_paths():
    paths = pd.read_csv("docs/49zzdc-paths.csv")
    cells = pd.read_csv("docs/49zzdc-cells.csv")
    pd.testing.assert_frame_equal(import_module("49zzdc_longer").audit(paths,cells),cells)
    assert len(paths)==10 and cells.bp_silent.all() and cells.bs_silent.all()
    d = pd.read_csv("docs/49zzdd-paths.csv")
    s = pd.read_csv("docs/49zzdd-counts.csv")
    assert s[s["mode"]=="reliable"].intermediates.tolist()==[148,144]
    assert set(d["mode"])=={"active","anatomical"}
    assert not d.reliable.any()
    for row in d.itertuples():
        path = list(map(int,row.path.split()))
        assert path[0]=={"left":720575940625867056,"right":720575940631349335}[row.origin]
        assert path[-1]==row.endpoint and len(set(path))==len(path)==row.hops+1
    for _,g in d.groupby("origin"):
        a,b = [g[g["mode"]==m] for m in ["active","anatomical"]]
        assert len(a)==164 and len(b)==281 and set(a.endpoint)<=set(b.endpoint)
        assert a.active.sum()==8


def test_signed_pam_paths_and_voltage():
    df = import_module("49zzdf_endpoints")
    d = df.audit(pd.read_csv("docs/49zzdf-inputs.csv"))
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/49zzdf-summary.csv"))
    assert not d.sugar_spikes.any() and not d.other_spikes.any()
    with np.load("docs/49zzdg-replay.npz") as f:
        v = import_module("49zzdg_pamvoltage").audit(f["v"])
    pd.testing.assert_frame_equal(v,pd.read_csv("docs/49zzdg-results.csv"))
    assert not v.near.any() and v[v.passed].root.tolist()==[720575940623398524]*2
