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


def test_integrating_combines_only_scores():
    avg = import_module("49zo_repeat").integrate
    bank = np.arange(10*20, dtype=float).reshape(10, 1, 1, 1, 1, 20)
    combined = avg(bank)
    np.testing.assert_array_equal(combined[..., 2:], bank[..., 2:])
    np.testing.assert_allclose(combined[9, ..., :2], bank[[9, 0, 1], ..., :2].mean(0))


def test_audit_rejects_mistimed_feedback():
    import pandas as pd
    import pytest
    audit = import_module("49zr_report").audit
    goal = l.sources(0)
    trace = pd.DataFrame(dict(ms=[50,100,150], neural_ms=[1000,1000,1100],
                              near=[0,0,0], right=[0,0,0], direction=[1.,1.,1.], match=[1.]*3,
                              count=[5]*3, walk=[1]*3, turn=[.8]*3, x=[0,0,goal[0]],
                              y=[0,0,goal[1]], yaw=[0]*3, up=[1]*3, distance=[22,22,0]))
    assert audit(trace, 0, "matched")[0] == 1
    trace.loc[2, "neural_ms"] = 1000
    with pytest.raises(AssertionError):
        audit(trace, 0, "matched")


def test_replication_tables_and_blind_labels():
    from pathlib import Path
    import pandas as pd
    docs = Path(__file__).resolve().parents[2] / "docs"
    for tag in ("rep", "rep3"):
        inputs = pd.read_csv(docs / f"49zq-{tag}-inputs.csv")
        assert len(inputs) == 240
        assert not inputs.duplicated(["start", "assignment", "near", "side", "odor"]).any()
        choices = pd.read_csv(docs / f"49zm-{tag}.csv")
        blind = choices[choices.arm == "blind"]
        assert len(blind) == 40
        assert blind.groupby(["seed", "layout"])["first"].nunique().max() == 1
        assert choices[choices.arm == "frozen"].timeout.sum() == 40


def test_published_live_trajectories():
    from pathlib import Path
    import pandas as pd
    docs = Path(__file__).resolve().parents[2] / "docs"
    single = import_module("49zr_report")
    choice = import_module("49zs_report")
    a = pd.read_csv(docs / "49zr-traces.csv")
    b = pd.read_csv(docs / "49zs-traces.csv")
    hits = {"matched": 0, "opposite": 0, "frozen": 0}
    for (_, side, _, arm), g in a.groupby(["seed", "side", "odor", "arm"]):
        hits[arm] += single.audit(g, side, arm)[0]
    assert hits == {"matched": 7, "opposite": 1, "frozen": 0}
    successes, controls = 0, 0
    for key, g in b.groupby(["seed", "layout", "assignment"]):
        result = choice.audit(g, *key)
        if key[2] >= 0:
            successes += int(result[3] == key[2])
        else:
            controls += 1
    assert (successes, controls) == (8, 4)
