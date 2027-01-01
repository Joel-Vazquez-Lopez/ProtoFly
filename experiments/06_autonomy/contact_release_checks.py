"""Reproduce the A112 delivery, safety and drift tables."""
import numpy as np
from contact_release import gain
from contact_release_report import analyze, load, reconstruct
from transfer_checks import tables


def test_causal_gain():
    ticks = np.arange(1,1101)
    for release in (410,500,850,1000):
        x = gain(ticks,release)
        np.testing.assert_array_equal(x[:release],gain(ticks,1000)[:release])
        assert (x[:200]==0).all() and (x[299:release]==1).all()
        assert (x[release+99:]==0).all() and np.all(np.diff(x[release-1:])<=0)
        assert np.max(abs(np.diff(x)))<=.015


def test_pause_timeout_and_truncation():
    walk = np.ones(150,dtype=bool)
    walk[50:80] = False
    for hit,trigger,reason,release in [(65,65,1,50),(None,129,2,100),(129,129,1,100)]:
        trace = np.zeros((150,10))
        if hit is not None:
            trace[hit,0] = .1
        end = np.cumsum(walk)
        log = np.column_stack([gain(end*10,release*10),np.full(150,-1),np.zeros(150)])
        log[trigger:,1:] = [release,reason]
        _,first,code,t,complete = reconstruct(trace,0,walk,0,log)
        assert first==hit and code==reason and t==release and complete
        _,first,code,t,complete = reconstruct(trace[:50],0,walk[:50],0,log[:50])
        assert first is None and code==0 and np.isnan(t) and not complete


def test_archive():
    frames = analyze(load(True))
    tables(112,frames)
    f = frames["feet"]
    assert f.contact.notna().equals(f.reason.eq("contact"))
    assert ((f.contact_age.dropna()>=40)&(f.contact_age.dropna()<100)).all()
    np.testing.assert_allclose(f.contact-f.fixed_contact,f.gain,equal_nan=True)
    p = frames["pairs"]
    np.testing.assert_allclose(p.yaw,p.H_reduction-p.N_reduction,atol=1e-10)
    np.testing.assert_allclose(p.vs_fixed,p.yaw-p.fixed)
    for r in frames["delivery"].itertuples():
        assert r.missing==r.timeouts+r.truncated
        assert r.common<=min(r.fixed_n,r.n-r.missing)
        assert r.passed==(r.swing>=.005 and r.contact>=.005 and r.coverage>=.75)
