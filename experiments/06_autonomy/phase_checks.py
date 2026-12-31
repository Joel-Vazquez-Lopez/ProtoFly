"""Recompute the matched state results from the public archives."""
import numpy as np
from phase_report import audit
from transfer_checks import tables


def check(exp):
    with np.load(f"docs/phase2-a{exp}-forks.npz") as archive:
        data = dict(archive)
    f = audit(data)
    tables(exp,f)
    t = f["turns"]
    assert t.groupby("source").size().tolist()==[43,43]
    assert not (t.gain & t.fall).any()
    assert not (t.shift_robust & ~t.shift_correct).any()
    for r in t.itertuples():
        assert r.shift_first<=r.shift_peak and r.native_first<=r.native_peak
    return data


def test_a85():
    check(85)


def test_a86():
    check(86)


def test_phase_history():
    from phase_history import compare, crossed
    f,smooth,data = compare()
    tables(86,f)
    result = crossed(smooth,data)
    tables(87,result)
    t = result["crossed"]
    np.testing.assert_allclose(t.history+t.phase,t.bb-t.aa,atol=1e-10)
    for r in t.query("change!=0 and stable").itertuples():
        flips = int((r.aa>0)!=(r.ab>0))+int((r.bb>0)!=(r.ba>0))
        assert r.pattern==["history","mixed","phase"][flips]


def test_sensory_phase():
    from sensory_phase_report import audit as audit_continuous
    with np.load("docs/phase2-a88-body.npz") as f:
        frames = audit_continuous(dict(f))
    tables(88,frames)
    p = frames["paired"].query("epoch>0")
    assert len(p)==135 and p.prior_sustained.sum()==98 and (p.before>0).sum()==115


def test_continuous_transfer():
    from phase_transfer import analyze
    f = analyze()
    tables(89,f)
    t = f["turns"]
    assert (t.query("prior==0 and switches==0").change==0).all()
    assert (t.query("switches>0").switch_window>=t.query("switches>0").first_walk).all()


def test_restricted():
    from restart_phase_report import compare
    with np.load("docs/phase2-a90-body.npz") as f:
        frames = compare(dict(f))
    tables(90,frames)
    assert len(frames["requests"])==101
    for s,i in zip(frames["events"].seed,frames["events"].window):
        with np.load("docs/phase2-a81-memory.npz") as f:
            w = f[f"{s}_memory_control"][:,3]
            assert w[i] and not w[i-1] and any(w[:i])
