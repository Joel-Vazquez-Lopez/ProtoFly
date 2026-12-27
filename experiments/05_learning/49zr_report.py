"""Audit continuous neural times, feedback and walking against saved trajectories."""
from importlib import import_module
from itertools import product

import numpy as np
import pandas as pd

loop = import_module("49zl_loop")


def audit(g, side, arm):
    goal = loop.sources(side)
    assert 0 < len(g) <= 48
    assert (g.distance.iloc[:-1] > 5).all()
    assert len(g) == 48 or g.distance.iloc[-1] <= 5
    assert g.match.nunique() == 1
    pose = np.array([0., 0., 0., 1.])
    state = (0, side)
    changes, low, walking = 0, 0, True
    direction = 0
    for t, r in enumerate(g.itertuples()):
        assert r.ms == 50*(t+1) and r.neural_ms == 1000+100*(t//2)
        if t % 2 == 0:
            new = state if arm == "frozen" else loop.sense(pose, goal)
            changes += int(new != state)
            state = new
            if r.direction != 0 or t == 0:
                direction = 1 if r.direction > 0 else -1
        assert state == (r.near, r.right)
        assert r.turn == direction*(.8 if r.match > 0 else .2)
        low = low+1 if r.count < 2 else 0
        walking = (walking and low < 2) or r.count >= 4
        assert r.walk == walking
        pose = np.array([r.x, r.y, r.yaw, r.up])
        assert abs(r.distance-np.linalg.norm(pose[:2]-goal)) < 1e-8
    return [int(r.distance <= 5), r.ms, g.distance.min(), g.up.min(), changes, r.match]


def report():
    rows, traces = [], []
    for key in product((490801, 490802), (0, 1), (0, 1), ("matched", "opposite", "frozen")):
        sd, side, o, arm = key
        g = pd.read_csv(f"results/exp49zr_{sd}_{side}_{o}_{arm}.csv")
        assert (g[["seed", "side", "odor", "arm"]] == list(key)).all().all()
        traces.append(g)
        rows.append([*key, *audit(g, side, arm)])
    df = pd.DataFrame(rows, columns="seed side odor arm hit ms closest up changes match".split())
    pd.concat(traces).to_csv("docs/49zr-traces.csv", index=False)
    df.to_csv("docs/49zr-results.csv", index=False)
    print(df.round(3).to_string(index=False))
    h = df.groupby("arm").hit.sum()
    d = df.groupby("arm").closest.mean()
    matched = df[df.arm == "matched"]
    print(h, d, "min up", df.up.min())
    print("pass", h.matched >= 7 and max(h.opposite, h.frozen) <= 2 and
          matched.groupby(["side", "odor"]).hit.sum().min() >= 1 and
          min(d.opposite, d.frozen)-d.matched >= 3 and df.up.min() >= .8 and
          matched.loc[matched.hit == 1, "changes"].min() >= 1)


if __name__ == "__main__":
    report()
