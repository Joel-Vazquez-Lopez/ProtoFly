"""Small tests of the 49z classifier, training splits and accounting."""
from importlib import import_module

import numpy as np

policy = import_module("49z_policy")
inputs = import_module("49z_inputs")


def explicit(x, labels):
    for fold in range(6):
        hold = np.arange(24)//4 == fold
        r = x[labels & ~hold].mean(axis=0)
        u = x[~labels & ~hold].mean(axis=0)
        if not (r.any() and u.any()):
            return False
        for obs, flag in zip(x[hold], labels[hold]):
            dist = np.linalg.norm(obs-u)**2 - np.linalg.norm(obs-r)**2
            if (dist if flag else -dist) <= 1e-12:
                return False
    return True


def test_distances_and_folds():
    labels = np.stack(list(policy.ASSIGNMENTS.values()))
    rng = np.random.default_rng(42)
    for noise in (0, 1, 4, 10):
        train = np.tile([[9, 1, 0], [1, 9, 0]], (12, 1))
        train += rng.integers(0, noise+1, size=train.shape)
        x = policy.unit(train)
        np.testing.assert_array_equal(policy.eligible(x, labels), [explicit(x,b) for b in labels])


def test_locality_silence_reversal():
    x = np.tile([[8, 2, 1], [2, 8, 1]], (12, 1))
    w = np.array([[1, 0, 0], [1, 0, 0], [0, 1, 0]])
    detector = policy.Detector(x, w, np.stack(list(policy.ASSIGNMENTS.values())))
    gates = detector.predict([[8, 2, 1], [8, 2, 900], [0, 0, 7], [5, 5, 0]])
    assert gates[0,:,0].tolist() == [True, True, False, False]
    assert not gates[1:].any() and not gates[..., 1:].any()


def test_balanced_assignments():
    bits = policy.schedules()
    assert bits.shape == (924, 24)
    assert len(np.unique(bits, axis=0)) == 924
    assert (bits[:, 0::2].sum(axis=1) == 6).all()
    assert (bits[:, 1::2] == ~bits[:, 0::2]).all()
    assert (bits == policy.ASSIGNMENTS["control"]).all(axis=1).sum() == 1


def test_prefix_and_shared_accounting():
    x = np.tile([[8, 2, 0], [2, 8, 0]], (12, 1))
    w = np.array([[1.], [2.], [1.]])
    detector = policy.Detector(x, w, policy.ASSIGNMENTS["DM1"][None])
    future = np.tile([5, 2, 9], (24, 1))
    full = x.copy()
    full[::2,2] = 4
    total, shared, opened = inputs.losses(detector, full, x, future, w, np.array([1,1,0], bool))
    np.testing.assert_allclose(total[0, ::2], .8 * 18)
    np.testing.assert_allclose(shared[0, ::2], .8 * 9)
    assert not total[0, 1::2].any()
    assert np.array_equal(opened, detector.predict(x))
