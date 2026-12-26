"""Data-free checks for count updates and balanced controls."""
from importlib import import_module

import numpy as np

rates = import_module("49v_rates")
controls = rates.controls


def test_local_counts():
    events = [(np.array([3, 0, 0, 2]), True), (np.array([1, 0, 5, 2]), False)]
    d = rates.rate_rule(events)
    np.testing.assert_allclose(d, [1-np.exp(-1.2), 0, 0, 0])
    np.testing.assert_array_equal(d, rates.rate_rule(reversed(events)))


def test_twenty_assignments_and_side_reversal():
    x = np.tile([[5, 0], [0, 5]], (12, 1, 1))
    for rule in (rates.rate_rule, controls.memory.depression):
        table, sides, margin, passed = controls.evaluate(x, np.ones(2), rule=rule)
        assert len(table) == 20 and max(table.values()) == 0
        assert (sides > .9).all() and margin > .9 and passed
        swapped = x.copy()
        swapped[7::2] = swapped[7::2, ::-1]
        _, sides, _, passed = controls.evaluate(swapped, np.ones(2), rule=rule)
        assert (sides[:, 1] < 0).all() and not passed


def test_training_does_not_read_held_out():
    trials = np.arange(72).reshape((12, 2, 3))
    events = list(controls.memory.schedule(trials[:6], 1))
    assert len(events) == 12 and sum(reward for _, reward in events) == 6
    assert max(max(x) for x, _ in events) < 36
