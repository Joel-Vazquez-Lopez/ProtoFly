"""Data-free checks for the 49n and 49o thresholds."""
from importlib import import_module

import numpy as np

network = import_module("49n_analyse")
lateral = import_module("49o_lateral")


def test_memory_gates():
    a = np.full((6, 2), 100)
    b = a.copy()
    b[:, 0] = 70
    assert network.evaluate(a, b, 0)[1]
    assert not network.evaluate(a, b, 1)[1]
    assert not network.evaluate(a, b, 2)[1]
    b[:, 1] = 90
    assert not network.evaluate(a, b, 0)[1]
    b[:] = a
    assert network.evaluate(a, b, 2)[1]
    b[:4, 1] = 50
    assert not network.evaluate(a, b, 1)[1]


def test_steering_bias_and_gate():
    w = np.zeros((6, 2, 4, 18), dtype=int)
    w[:, 0, 0] = 2
    w[:, 1, 1] = 2
    assert not lateral.analyse(w)[-1]
    w[:, :, 2] = 4
    assert lateral.analyse(w)[-1]
    w[:, :, 0] += 3
    assert lateral.analyse(w)[-2] == 6
    assert not lateral.analyse(w)[-1]
