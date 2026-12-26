"""Small deterministic tests for 49zc–d."""
from importlib import import_module

import numpy as np
import pandas as pd

a = import_module("49zd_action")
v = a.v


def test_reversal_threshold_ties_and_leak():
    x = np.full((3, 10, 2, 2, 2), 10)
    lock = pd.DataFrame(dict(root=[1, 2], name=["a", "b"], sign=[1, -1]))
    for o in range(2):
        x[o+1, :, :, o] += [3, -3]
    bins = np.zeros((*x.shape, 18))
    bins[..., 5] = x
    table = v.evaluate(x, bins, lock)
    assert table.passed.all() and (table.onset_ms == 350).all()
    x[1:, 0, ..., 0] = 10
    x[0, ..., 1] = 11
    table = v.evaluate(x, bins, lock)
    assert table.hits.tolist() == [9, 10] and not table.passed.any()


def test_motion_and_onsets():
    pts = np.zeros((2, 19, 4))
    pts[0, :, 0] = np.arange(19)*.1
    pts[0, 4:7, 2] = [.2, .4, .6]
    pts[0, 7:, 2] = .6
    pts[0, 10:, 2] = .8
    m = a.measures(pts)
    np.testing.assert_allclose(m["turns"], [1/.7, 0])
    np.testing.assert_allclose(m["speed"], [2, 0])
    np.testing.assert_allclose(m["stopped"], [0, 1])
    np.testing.assert_allclose(m["persistence"], [1, 0])


def test_hysteresis():
    w = np.zeros((4, 18))
    w[2, :4] = 4
    w[2, 6:8] = [3, 4]
    w[0, 4] = 9
    walk, turn = a.commands(w)
    assert walk[:4].tolist() == [True, False, False, True]
    assert turn[0] == 1


def test_edge_loss_requires_every_stratum_and_nine_seeds():
    gate = import_module("49ze_edge").loss_gate
    intact = np.full((10, 2, 2), 10.)
    cut = intact*.4
    cut[0] = intact[0]
    assert gate(intact, cut)[2]
    cut[:, 0, 0] = 6
    assert not gate(intact, cut)[2]
    cut[:] = 0
    cut[:2] = intact[:2]
    assert not gate(intact, cut)[2]


def test_ipsilateral_reverses_with_source():
    combine = import_module("49zf_bilateral").summaries
    data = combine(np.array([[[5, 6], [1, 2]]]), np.array([[[1, 2], [5, 6]]]))
    np.testing.assert_array_equal(data["ipsi_minus_contra"], np.full((1, 2, 2), 4))
    np.testing.assert_array_equal(data["common"], [[[3, 4], [3, 4]]])


def test_relay_requires_consistent_comparators():
    classify = import_module("49zg_relays").classify
    assert classify(np.array([-2, -2, -2, -2])) == "pass"
    assert classify(np.array([-2, -2, 3, -2])) == "weak"
    assert classify(np.array([-2, -2, 0, 0])) == "inconclusive"
