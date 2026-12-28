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
