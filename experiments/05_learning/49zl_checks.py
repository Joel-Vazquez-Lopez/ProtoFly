"""Small feedback tests independent of the brain simulator and physics packages."""
from importlib import import_module

import numpy as np

l = import_module("49zl_loop")
m = import_module("49zm_choice")


def test_heading_and_intensity():
    source = np.array([10., 4.])
    assert l.sense([0, 0, 0, 1], source) == (1, 0)
    assert l.sense([0, 0, np.pi/2, 1], source) == (1, 1)
    assert l.sense([-5, 0, 0, 1], source) == (0, 0)


def test_reflection_and_channel_swap():
    for layout in (0, 1):
        a = m.geometry(layout, 0)
        b = m.geometry(1-layout, 1)
        np.testing.assert_allclose(a*[1, -1], b)
        np.testing.assert_allclose(a, m.geometry(1-layout, 0)[::-1])
        np.testing.assert_allclose(np.linalg.norm(a, axis=1)[layout], 18)
        assert np.sign(a[0, 1]) == 1-2*layout


def test_order_independence_except_ties():
    a, b = [1., -.3], [-1., .8]
    assert m.select([a, b], False)[1:] == m.select([b, a], False)[1:] == (b, -.8)
    assert m.select([a, a], False) == (0, a, .2)
    assert m.select([a, a], True) == (0, a, .8)


class MovingBody:
    def step(self, commands):
        return np.array([0., 0., np.pi, 1.])


def test_feedback_uses_updated_heading_after_two_windows():
    bank = np.ones((2, 2, 20))
    bank[:, 1, 0] = -1
    goal = l.sources(0)
    live = l.run(MovingBody(), bank, goal, "matched")
    frozen = l.run(MovingBody(), bank, goal, "frozen")
    assert [r[3] for r in live[:3]] == [.8, .8, -.8]
    assert [r[3] for r in frozen[:3]] == [.8, .8, .8]


def test_rotating_response_index_and_contact_stop():
    banks = np.ones((10, 2, 2, 2, 20))
    banks[0, ..., 0] = -1
    live = m.trial(MovingBody(), banks, m.geometry(0), 9, "live", rotate=True)
    assert [r[6] for r in live[:3]] == [.8, .8, -.8]
    assert len(l.run(MovingBody(), banks[0, :, :, 0], np.array([3., 0.]), "matched")) == 1
