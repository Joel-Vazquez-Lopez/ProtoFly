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


def test_output_bounds():
    report = import_module("49z_report")
    base = np.full((12, 2), 100)
    count = np.tile([[75, 108], [92, 75]], (12, 1, 1)).transpose(1, 0, 2)
    local = np.tile([[70, 96], [104, 70]], (12, 1, 1)).transpose(1, 0, 2)
    assert report.evaluate(base, count, local, base) == [True, True, True]
    local[0, 0, 1] -= 1
    local[1, 0, 1] += 1
    assert report.evaluate(base, count, local, base-10) == [False, False, False]


def test_body_signs_and_transfer():
    body = import_module("49z_body")
    points = np.zeros((3, 6, 2, 2, 19, 4))
    points[..., 0] = np.linspace(0, 6, 19)
    points[..., 3] = 1.
    points[:, :, 0, :, -1, 2] = .3
    points[:, :, 1, :, -1, 2] = -.3
    scores, _, _, sides = body.metrics(points)
    assert sides.all()
    assert not body.transfer(scores)[1].any()
    scores[1, :, :, 0] += .2
    scores[2, :, :, 1] += .2
    assert body.transfer(scores)[1].all()
    scores[1, :3, 1, 0] -= .2
    assert body.transfer(scores)[1].tolist() == [False, True]


def test_literal_validation_on_all_balanced_masks():
    # A perfectly separable odour code must not classify arbitrary pair labels.
    bits = policy.schedules()
    features = np.tile(np.eye(2), (12,1))
    assert not policy.eligible(features, bits).any()
    assert not any(explicit(features, b) for b in bits)
