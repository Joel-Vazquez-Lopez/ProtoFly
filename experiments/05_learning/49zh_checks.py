"""Small checks for 49zh–i. No simulator or trial files required."""
from importlib import import_module

import numpy as np
import pandas as pd

h = import_module("49zh_active")
test_readout = import_module("49zh_validate")
body = import_module("49zi_body")


def test_ridge_equivalence_and_inference():
    rng = np.random.default_rng(42)
    x = rng.normal(size=(8, 20))*4
    x[:, 1] = 2
    y = np.tile([1, -1], 4)
    center, weight = h.ridge(x, y)
    scale = np.maximum(1, x.std(0))
    z = (x-center)/scale
    expected = z @ np.linalg.solve(z.T@z+10*np.eye(20), z.T@y)
    model = pd.DataFrame(dict(index=np.arange(20), center=center, beta=weight))
    np.testing.assert_allclose(test_readout.predict(x, model), expected)
    np.testing.assert_allclose(test_readout.predict(x[3], model), expected[3])


def test_switches_require_correct_pairs():
    x = -np.ones((3, 10, 2, 2))
    x[1, :, :, 0] = 1
    x[2, :, :, 1] = 1
    assert test_readout.check(x)
    x[1, :2, 0, 0] = -1
    x[2, 2:4, 0, 0] = 1
    assert not test_readout.check(x)


def test_side_and_baseline():
    x = np.ones((3, 10, 2, 2))
    x[:, :, 1] = -1
    assert test_readout.check(x, True)
    x[0, :5, 0, 0] = -1
    assert not test_readout.check(x, True)


def test_gate_and_blinding():
    assert body.target(True, True, False) == .8
    for side in (True, False):
        assert body.target(side, True, True) == body.target(side, False, False)
    rng = np.random.default_rng(11)
    for w in rng.integers(0, 4, size=(100, 2, 18)):
        expected = []
        walking, low = True, 0
        for total in w.sum(0):
            drive = min(1, total/8)
            low = low + 1 if drive < .25 else 0
            if walking and low >= 2:
                walking = False
            elif not walking and drive >= .5:
                walking = True
            expected.append(walking)
        assert tuple(expected) == body.walking_key(w)


def test_lateral_distance_in_body_frame():
    pts = np.zeros((2, 2, 19, 4))
    pts[..., 0, 2] = np.pi/2
    pts[..., -1, 0] = -5
    np.testing.assert_allclose(body.progress(pts), [[5, 5], [-5, -5]])


def test_portable_readout_reorders_roots(tmp_path):
    from protofly.agents.conditional_readout import ConditionalReadout
    path = tmp_path / "weights.csv"
    path.write_text("model,root,center,beta\nside,101,2,1\ndescending,202,5,-2\n")
    model = ConditionalReadout(path, {101: 1, 202: 0}, branch="descending")
    decision = model.observe([3, 5])
    assert decision.turn_target() == .8 and decision.turn_target(blind=True) == .2
    assert model.observe([9, 0]).turn_target() == -.2


def test_published_pairing_and_blind_control():
    from pathlib import Path
    docs = Path(__file__).resolve().parents[2] / "docs"
    scores = pd.read_csv(docs / "49zh-scores.csv")
    assert len(scores) == 120
    assert (scores.side.gt(0) == scores.source.eq("L")).all()
    assert (scores.direct.gt(0) == scores.case.eq("local_"+scores.odour)).all()
    trials = pd.read_csv(docs / "49zi-body.csv")
    for metric, minimum in (("signed_yaw", .1), ("progress", 1.)):
        table = trials.pivot(index=["blind", "side", "odour", "seed"], columns="condition", values=metric)
        diff = table.matched-table.opposite
        assert len(diff) == 80 and (diff.loc[0] > 0).all()
        assert diff.loc[0].groupby(level=[0, 1]).mean().min() >= minimum
        assert diff.loc[1].groupby(level=[0, 1]).mean().abs().max() < minimum


def test_locked_models_and_disjoint_seeds():
    from pathlib import Path
    docs = Path(__file__).resolve().parents[2] / "docs"
    mixed = import_module("49zk_mixed")
    train = set(h.p.SEEDS) | set(h.v.SEEDS) | set(h.p.trials.TRANSFER_SEEDS)
    assert not train.intersection(h.SEEDS+mixed.SEEDS)
    assert len(set(h.SEEDS+mixed.SEEDS)) == 20
    a = pd.read_csv(docs / "49zh-weights.csv")
    b = pd.read_csv(docs / "49zk-weights.csv")
    assert a.groupby("model").size().to_dict() == {"descending": 20, "direct": 4, "side": 1303}
    assert b.groupby("model").size().to_dict() == {"mixed": 34, "side": 1303}
    pd.testing.assert_frame_equal(a[a.model == "side"], b[b.model == "side"])
