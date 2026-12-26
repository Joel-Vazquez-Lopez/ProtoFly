"""Data-free checks for the 49l and 49m gates in the brain environment."""
from importlib import import_module

import numpy as np

fresh = import_module("49l_analyse")
memory = import_module("49m_memory")


def test_fixed_seeds_and_ties():
    assert fresh.SEEDS == tuple(range(49103, 49115))
    mb = np.full((12, 2, 2), 100)
    mb[:, 1, 0] = 70
    motor = np.full((12, 2, 2, 4), 20)
    motor[:10, 1, 0, 1] += 6
    assert fresh.evaluate(mb, motor)[:2] == (True, True)
    motor[9, 1, 0, 1] -= 6
    motor[0, 1, 0, 1] += 6
    mb[:, 1, 1] = 90
    assert fresh.evaluate(mb, motor)[:2] == (False, False)


def test_reward_reversal_and_control():
    x = np.tile([[1, 0, 5, 0], [0, 4, 1, 0]], (12, 1, 1))
    first, reverse, control = memory.memories(x, np.arange(4))
    np.testing.assert_allclose(first, [1-np.exp(-3), 0, 0, 0])
    np.testing.assert_allclose(reverse, [0, 1-np.exp(-3), 0, 0])
    assert not control.any()
    before = first.copy()
    x[6:] = 0
    np.testing.assert_array_equal(memory.memories(x, np.arange(4))[0], before)


def test_weighted_fraction():
    result = memory.score(np.array([[[1, 2, 3], [0, 1, 1]]]),
                          np.array([3, 1, 0]), np.array([.5, 0, 1]))
    np.testing.assert_allclose(result, [[.3, 0]])


def test_controller_thresholds_and_filter():
    controller = import_module("49l_controller").controller
    windows = np.zeros((4, 6), dtype=int)
    windows[0] = 4
    windows[2] = [1, 1, 3, 4, 2, 0]
    gate, average = controller(windows, True)
    np.testing.assert_array_equal(gate, [True, False, False, True, True, True])
    np.testing.assert_allclose(average.mean(), 1-(1-np.exp(-3))/3)
    np.testing.assert_array_equal(controller(windows, False)[0], [False]*3 + [True]*3)
