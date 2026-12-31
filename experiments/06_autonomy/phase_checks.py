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
