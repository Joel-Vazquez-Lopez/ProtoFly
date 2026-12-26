"""Small data-free checks. Run with the brain environment after changing 49j analysis."""
from importlib import import_module

import numpy as np
from scipy.sparse import csr_matrix

analysis = import_module("49j_analyse")


def test_opposing_changes():
    x = np.full((3, 2, 3, 2), 10)
    x[1, 0] += [2, -2]
    assert analysis.response(x)[1].all()
    assert not analysis.response(x.sum(axis=-1, keepdims=True))[1].any()
    x[1, 1, :, 0] += 1  # exactly 10% fails the strict specificity test
    x[2, 0, :, 1] -= 1  # control outside ±5%
    relay, motor = analysis.response(x)
    assert relay.all() and not motor.any()


def test_single_seed_and_floor():
    x = np.zeros((3, 2, 3, 2), dtype=int)
    x[1, 0, :, 0] = [3, 0, 0]
    x[1, 0, :, 1] = [1, 1, 0]
    assert not any(mask.any() for mask in analysis.response(x))
    x[1, 0, :, 0] = [2, 1, 0]
    assert all(mask[0] for mask in analysis.response(x))


def test_shortest_then_bottleneck():
    # 0 → 2 → 4 wins over 0 → 1 → 4 despite inhibition. 5 is disconnected.
    graph = csr_matrix(([8, -7, 2, 6, 12, 12], ([0, 0, 1, 2, 0, 3], [1, 2, 4, 4, 3, 1])),
                       shape=(6, 6))
    assert list(analysis.routes(graph, [0, 5], 4)) == [[0, 2, 4], [5]]
