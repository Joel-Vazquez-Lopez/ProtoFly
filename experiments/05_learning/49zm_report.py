"""Audit position, choice, command and first contact for 49zm."""
import argparse
from importlib import import_module

import numpy as np
import pandas as pd

loop = import_module("49zl_loop")


def report(tag, shift=None, rotation=False):
    data = np.load(f"results/exp49zl_{tag}.npy")
    name = f"49zm_{tag}" if shift is None else f"49zn_{shift}"
    if rotation:
        name = "49zp_rotate"
    frame = pd.read_csv(f"results/exp{name}.csv")
    blind = frame[frame.arm == "blind"]
    a, b = [blind[blind.reward == r].drop(columns="reward").reset_index(drop=True) for r in (0, 1)]
    pd.testing.assert_frame_equal(a, b)
    rows = []
    for key, group in frame.groupby(["seed", "layout", "reward", "arm"]):
        seed, layout, reward, arm = key
        goals = import_module("49zm_choice").geometry(layout, shift)
        bank = data[seed, 0 if arm == "blind" else reward+1]
        pose = np.array([0., 0., 0., 1.])
        low, walking, changes = 0, True, 0
        for t, r in enumerate(group.itertuples()):
            if t % 2 == 0:
                if not t or arm != "frozen":
                    new = [loop.sense(pose, g) for g in goals]
                    if t and new != state:
                        changes += 1
                    state = new
                if shift is not None or (rotation and arm != "frozen"):
                    bank = data[(seed+t//2)%10, 0 if arm == "blind" else reward+1]
                scores = [bank[(*state[o], o)][1] for o in (0, 1)]
                best = (seed+t//2)%2 if scores[0] == scores[1] else int(scores[1] > scores[0])
                x = bank[(*state[best], best)]
            assert (*state[0], *state[1]) == (r.near1, r.right1, r.near4, r.right4)
            assert best == r.selected and r.ms == (t+1)*50
            assert r.turn == (1 if x[0] > 0 else -1)*(.8 if x[1] > 0 or arm == "blind" else .2)
            low = low+1 if x[2+t%18] < 2 else 0
            walking = (walking and low < 2) or x[2+t%18] >= 4
            assert walking == r.walking
            pose = np.array([r.x, r.y, r.yaw, r.up])
            d = np.linalg.norm(goals-pose[:2], axis=1)
            assert abs(d-[r.d1, r.d4]).max() < 1e-8
            if t+1 < len(group):
                assert min(d) > 5
        assert r.ms <= 2400 and (min(d) <= 5 or r.ms == 2400)
        first = int(d.argmin()) if min(d) <= 5 else -1
        rows.append([*key, reward^layout, r.ms, first, int(first == reward),
                     int(first == 1-reward), int(first < 0), changes, group.up.min()])
    df = pd.DataFrame(rows, columns="seed layout reward arm side ms first correct wrong timeout changes up".split())
    if shift is not None:
        assert len(df) == 80
        df["far"] = df.side ^ shift
        df["geometry"] = shift
        return df
    assert len(df) == 120
    df.to_csv("docs/49zp-rotate.csv" if rotation else f"docs/49zm-{tag}.csv", index=False)
    print(df.groupby(["arm", "reward", "side"])[["correct", "wrong", "timeout"]].sum())
    live = df[df.arm == "live"]
    switch = live.groupby(["seed", "layout"]).correct.min().unstack()
    groups = live.groupby(["reward", "side"])
    rates = df.groupby("arm").correct.mean()
    print("switches", switch.sum().tolist(), "both", switch.min(axis=1).sum(), "min up", df.up.min(),
          "median contact ms", live[live.correct == 1].ms.median())
    print("pass", groups.correct.sum().min() >= 8 and groups.wrong.sum().max() <= 1 and
          df.up.min() >= .8 and live.loc[live.correct == 1, "changes"].min() >= 1 and
          switch.sum().min() >= 8 and switch.min(axis=1).sum() >= 8 and
          rates.live - max(rates.blind, rates.frozen) >= .30)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    report("fresh" if parser.parse_args().fresh else "dev")
