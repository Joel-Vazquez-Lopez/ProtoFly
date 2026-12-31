"""Recompute the matched pulse response."""
import numpy as np
from steering_pulse import BASE, audit
from transfer_checks import tables


def test_pulses():
    with np.load(BASE+"body.npz") as f:
        frames = audit(dict(f))
    tables(79,frames)
    assert len(frames["pairs"])==8
    assert len(frames["pulses"])==18
