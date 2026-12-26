"""49zl. Audit closed-loop traces independently of the simulator."""
import argparse
from importlib import import_module

import numpy as np
import pandas as pd

loop = import_module("49zl_loop")


def report(tag):
    frame = pd.read_csv(f"results/exp49zl_{tag}.csv")
    data = np.load(f"results/exp49zl_{tag}.npy")
    rows = []
    for key, group in frame.groupby(["seed", "side", "odor", "arm"]):
        seed, side, odor, arm = key
        goal = loop.sources(side)
        bank = data[seed, 2-odor if arm == "opposite" else 1+odor, :, :, odor]
        assert len(group) <= 48
        assert (group.distance.iloc[:-1] > 5).all()
        assert len(group) == 48 or group.distance.iloc[-1] <= 5
        pose = np.array([0., 0., 0., 1.])
        low, walking = 0, True
        changes = 0
        for t, r in enumerate(group.itertuples()):
            if t % 2 == 0 and (t == 0 or arm != "frozen"):
                new = loop.sense(pose, goal)
                if t and new != state:
                    changes += 1
                state = new
            assert state == (r.near, r.right) and r.ms == 50*(t+1)
            sample = bank[state]
            assert r.turn == np.sign(sample[0])*(.8 if sample[1] > 0 and arm != "blind" else .2)
            low = low+1 if sample[2+t%18] < 2 else 0
            walking = (walking and low < 2) or sample[2+t%18] >= 4
            assert walking == r.walking
            pose = np.array([r.x, r.y, r.yaw, r.up])
            assert abs(np.linalg.norm(goal-pose[:2])-r.distance) < 1e-8
        rows.append([*key, r.ms, group.distance.min(), r.distance <= 5, changes, group.up.min()])
    df = pd.DataFrame(rows, columns="seed side odor arm ms closest hit changes up".split())
    assert len(df) == 160
    df.to_csv(f"docs/49zl-{tag}.csv", index=False)
    print(df.groupby(["side", "odor", "arm"]).agg({"hit":"sum", "closest":"mean", "changes":"min", "up":"min"}).round(3))
    wide = df.pivot(index=["seed", "side", "odor"], columns="arm", values="closest")
    d = wide.sub(wide.matched, axis=0)
    means = d.groupby(level=[1, 2]).mean()
    wins = (d.opposite.groupby(level=0).mean() > 0).sum()
    print(means.round(3), "wins", wins)
    m = df[df.arm == "matched"]
    print("pass", m.groupby(["side", "odor"]).hit.sum().min() >= 8 and
          means.opposite.min() >= 3 and means.blind.min() >= 3 and means.frozen.min() >= 2 and
          wins >= 9 and df.up.min() >= .8 and (m.loc[m.hit, "changes"] >= 1).all())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    report("fresh" if parser.parse_args().fresh else "dev")
