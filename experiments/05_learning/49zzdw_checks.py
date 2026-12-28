"""Public replay checks for terminal drive and the MBON mask correction."""
from importlib import import_module

import numpy as np
import pandas as pd


def read(key):
    return pd.read_csv("docs/49zz"+key+".csv")


def replay(key):
    with np.load("docs/49zz"+key+".npz") as f:
        return dict(f)


def compare(keys,frames):
    for key,frame in zip(keys.split(),frames,strict=True):
        pd.testing.assert_frame_equal(frame,read(key),check_dtype=False,rtol=1e-10,atol=1e-10)


def test_tonic_terminals():
    dw = import_module("49zzdw_terminals")
    s,c,l = dw.audit(read("dw-events"),read("dw-counts"))
    compare("dw-summary dw-contacts dw-reduction dw-edges",[s,c,l,dw.expected()])
    assert l.passed.all() and l.baseline.sum()==2252 and not s.passed.any()
    assert len(dw.expected())==18 and len(c)==32 and not s.late_c.sum()


def test_archived_scope():
    dx = import_module("49zzdx_afferents")
    dy = import_module("49zzdy_boundary")
    dz = import_module("49zzdz_cb0546")
    hits,t = dx.audit(read("dx-nodes"),read("dx-edges"),**replay("dx-replay"))
    assert hits.empty and not t.net_sign.any()
    p = dy.audit(read("dy-nodes"),read("dy-first"),read("dy-last"),**replay("dy-replay"))
    z = dz.audit(read("dz-edges"),**replay("dz-replay"))
    compare("dx-targets dy-paths dz-results",[t,p,z])


def test_fixed_graph():
    eb = import_module("49zzeb_fixed")
    e = read("eb-edges")
    p,t = eb.audit(read("eb-nodes"),e,read("eb-first"),read("eb-last"),**replay("eb-replay"))
    compare("eb-paths eb-targets",[p,t])
    assert len(e)==4231 and e.source.nunique()==1747 and e.target.nunique()==301
    assert not t.net_sign.any() and not p[p.incomplete].joint.any()
    assert p.joint.sum()==12 and set(p[p.joint].relay)=={eb.dz.ROOT}
    impact = import_module("49zzeb_impact")
    z,s = impact.audit(read("eb-added"),**replay("eb-extra"))
    compare("eb-relay eb-active",[z,s])
    assert not z[z["mode"]=="signed"].crossed.any()


def test_native_voltage():
    ea = import_module("49zzea_native")
    data = replay("ea-replay")
    for key in ["extra","lengths"]:
        np.testing.assert_array_equal(data[key],replay("eb-extra")[key])
    d,s = ea.audit(**data)
    compare("ea-effects ea-summary",[d,s])
    assert d.error.max()<=1e-6 and len(s)==28


def test_revised_scope():
    ec = import_module("49zzec_scope")
    d = read("ec-drive")
    g = d[d["mode"]=="fixed"]
    cu = import_module("49zzcu_drive").audit(g[g.cell.isin(["PAM05","PAM06","PAM08"])])
    ref = read("df-inputs")
    keys = ["tag","panel","history","root"]
    ref["total"] = g.set_index(keys).loc[pd.MultiIndex.from_frame(ref[keys]),"net"].to_numpy()
    df = import_module("49zzdf_endpoints").audit(ref)
    leaders = ec.dp.up.audit(pd.concat([read("do-inputs"),read("ec-leader-extra")],ignore_index=True))
    compare("ec-types ec-terminals ec-leaders",[cu,df,leaders])
    assert set(read("ec-members").root)>set(read("du-members").query("cutoff==0.5").root)
    assert len(read("ec-edges"))==220


def test_expanded_cut():
    dv = import_module("49zzdv_interrupt")
    s = dv.audit(read("ed-bins"),read("ed-edges"),corrected=True)
    compare("ed-summary",[s])


def test_conditional_recruitment():
    d,s = import_module("49zzee_gain").audit()
    compare("ee-trials ee-summary",[d,s])
    passing = s.groupby(["side","gain"]).passed.all()
    assert set(passing[passing].index)=={("both",8),("right",16)}
    g = s[(s.side=="both")&(s.gain==8)]
    assert g.c.sum()==32 and g.d.sum()==0


def test_live_relay():
    ef = import_module("49zzef_live")
    d,s = ef.audit(**replay("ef-replay"))
    compare("ef-trials ef-summary",[d,s])
    relay = s[s.group==str(ef.ea.dz.ROOT)]
    assert relay.passed.all() and relay.c.sum()==395 and not relay.d.sum()
    assert not d.pooled.any() and s.groupby("group").voltage_pass.all().sum()==4


def test_output_gap():
    d,s = import_module("49zzeg_gap").audit()
    compare("eg-trials eg-summary",[d,s])
    assert not s.residual_pass.any() and d.gap.min()>7
    passed = s.groupby(["root","gain"]).passed.all()
    assert passed[passed].index.get_level_values("gain").min()==32


def test_native_convergence():
    d,e,s = import_module("49zzeh_convergence").audit(**replay("eh-replay"))
    compare("eh-trials eh-sources eh-summary",[d,e,s])
    assert not d.crossed.any() and d.error.max()<1e-6


def test_population_capacity():
    p,_ = import_module("49zzei_population").audit(**replay("ei-replay"))
    compare("ei-summary",[p])
    assert p.possible.sum()==11 and p.both.sum()==9
    assert not p.selective.any() and not p.candidate.any()


def test_recruitable_intersection():
    ej = import_module("49zzej_overlap")
    p,s = ej.overlap()
    assert not p.preferred.any() and p.possible.sum()==19
    compare("ej-overlap",[s])
    e,d = ej.audit(**replay("ej-replay"))
    compare("ej-edges ej-summary",[e,d])
    assert d[d["mode"]=="signed"].suppressed.all() and not d.selective.any()


def test_silent_coverage():
    p,s = import_module("49zzek_coverage").audit()
    compare("ek-targets ek-sources",[p,s])
    assert len(p)==135 and (p.degree>0).sum()==109 and not p.other.any()
    pair = s[s.scope=="all"].head(2)
    assert pair.cell.eq("DPM").all() and pair.added.sum()==58 and not pair.other_events.any()


def test_bilateral_dpm_inputs():
    el = import_module("49zzel_dpm")
    d,z,o,s = el.audit(read("el-inputs"),**replay("el-replay"))
    compare("el-trials el-sources el-outputs el-summary",[d,z,o,s])
    assert not z.response.any() and o[o.missing].target.nunique()==58
    assert not d.early.any() and not d.late.any()
    assert d[d["mode"]=="signed"].crossed.sum()==11
    assert not s.passed.any() and not s.voltage_pass.any()


def test_bilateral_dpm_state():
    em = import_module("49zzem_native")
    d,h,s = em.audit(**replay("em-replay"))
    compare("em-trials em-crossings em-summary",[d,h,s])
    assert len(d)==128 and len(h)==11 and len(s)==16
    assert d[["error","contact_error"]].max().max()<=1e-6
    np.testing.assert_allclose(h.neutral+h.state+h.pending,h.measured,atol=1e-6,rtol=0)
    assert (h.measured<=-45).all() and (h.neutral>-45).all()
