import numpy as np
from sustained_turn import analyze, onset
from transfer_checks import tables


def test_onset():
    assert onset([.05,0,0])==50
    assert onset([.06,-.06,.08,0])==-1
    assert onset([.06,-.06,.08,0,0])==150
    assert onset([.06,0,0,-.02])==-1


def test_comparison():
    frames = analyze()
    tables(82,frames)
    d = frames["epochs"]
    assert len(d)==540 and not (d.sustained & ~d.robust).any()
    np.testing.assert_allclose(d.positive+d.negative,d.yaw,atol=1e-10)
    for r in frames["comparisons"].itertuples():
        assert r.gain==r.more_positive+r.less_negative+r.tied
        assert r.sustained_gain-r.sustained_loss==r.left_delta+r.right_delta
