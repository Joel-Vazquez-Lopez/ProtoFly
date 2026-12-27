"""49zs. Verify two simultaneous channels and score paired first contacts."""
from importlib import import_module
from itertools import product

import numpy as np
import pandas as pd

loop = import_module("49zl_loop")


def audit(g, sd, layout, assignment):
    assert (g[["seed", "layout", "assignment"]] == [sd, layout, assignment]).all().all()
    assert g.score1.nunique() == g.score4.nunique() == g.chosen.nunique() == 1
    assert 0 < len(g) <= 48
    order = [sd-490901, 490902-sd]
    scores = g[["score1", "score4"]].iloc[0].to_numpy()
    chosen = max(order, key=lambda o: scores[o])
    goals = np.stack([loop.sources(layout), loop.sources(1-layout)])
    pose = np.array([0., 0., 0., 1.])
    changes, wrong, ties, updates, low, walking = 0, 0, 0, 0, 0, True
    for t, r in enumerate(g.itertuples()):
        assert r.ms == (t+1)*50 and r.neural_ms == 2100+100*(t//2)
        assert r.chosen == chosen
        if t % 2 == 0:
            new = [loop.sense(pose, goal) for goal in goals]
            if t and new != state:
                changes += 1
            state = new
            diff = (r.diff1, r.diff4)[chosen]
            updates += 1
            if diff:
                assert r.direction == np.sign(diff)
                wrong += int(r.direction != 1-2*state[chosen][1])
            else:
                ties += 1
        assert (*state[0], *state[1]) == (r.near1, r.right1, r.near4, r.right4)
        low = low+1 if r.count < 2 else 0
        walking = (walking and low < 2) or r.count >= 4
        assert r.walking == walking
        pose = np.array([r.x, r.y, r.yaw, r.up])
        dist = np.linalg.norm(goals-pose[:2], axis=1)
        assert abs(dist-[r.d1, r.d4]).max() < 1e-8
        if t+1 < len(g):
            assert min(dist) > 5
    assert r.ms == 2400 or min(dist) <= 5
    first = int(dist.argmin()) if min(dist) <= 5 else -1
    return [*scores, chosen, first, r.ms, g.up.min(), changes, updates, wrong, ties]


def report():
    rows, traces = [], []
    for key in product((490901, 490902), (0, 1), (0, 1, -1)):
        sd, layout, assignment = key
        g = pd.read_csv(f"results/exp49zs_{sd}_{layout}_{assignment}.csv")
        rows.append([*key, *audit(g, *key)])
        traces.append(g)
    df = pd.DataFrame(rows, columns=("seed layout assignment score1 score4 chosen first ms up changes "
                                     "updates wrong_side ties").split())
    df.to_csv("docs/49zs-results.csv", index=False)
    pd.concat(traces).to_csv("docs/49zs-traces.csv", index=False)
    print(df.round(3).to_string(index=False))
    live = df[df.assignment >= 0].copy()
    live["correct"] = live["first"] == live.assignment
    live["side"] = live.layout ^ live.assignment
    blind = df[df.assignment == -1]
    blind_correct = (blind["first"] >= 0).sum()
    hits = live.correct.sum()
    wrong = ((live["first"] >= 0) & ~live.correct).sum()
    switches = live.groupby(["seed", "layout"]).correct.min().sum()
    print("ranking correct", (live.chosen == live.assignment).sum(), "tracked", (df.chosen == df["first"]).sum())
    print("hits", hits, "wrong", wrong, "switches", switches, "blind correct", blind_correct)
    print("pass", hits >= 7 and wrong <= 1 and switches >= 3 and
          live.groupby(["assignment", "side"]).correct.sum().min() >= 1 and df.up.min() >= .8 and
          live.loc[live.correct, "changes"].min() >= 1 and (hits-blind_correct)/8 >= .30)


if __name__ == "__main__":
    report()
