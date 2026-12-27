"""49zv. Reconstruct the decisions and inspect MN9 reinforcement and reversal."""
from importlib import import_module

import numpy as np
import pandas as pd

loop = import_module("49zl_loop")
Memory = import_module("49zt_encounters").Memory


def report():
    results, traces, inputs = [], [], []
    for block in (0, 1):
        with np.load(f"results/exp49zv_{block}.npz") as r:
            samples = r["samples"]
            records = r["records"]
            trajectory = r["trajectories"]
        inputs.append(samples)
        df = pd.DataFrame(records, columns=("initial episode seed layout first sugar chosen contact mn9 ms "
                                             "up first_score second_score").split())
        for col in df.columns[:10]:
            df[col] = df[col].astype(int)
        path = pd.DataFrame(trajectory, columns=("initial episode ms near1 right1 near4 right4 diff1 diff4 direction "
                                                 "count walking x y yaw up d1 d4").split())
        traces.append(path)
        memory, frozen = Memory(), Memory()
        for i, row in enumerate(df.itertuples()):
            assert row.seed == 491001+i and row.sugar == block ^ int(i >= 4)
            assert row.first == (i//2)%2 and row.layout == i%2
            obs = samples[i]
            selected, vector, scores = memory.choose(obs)
            assert row.chosen == row.first ^ selected
            np.testing.assert_allclose(scores, [row.first_score, row.second_score])
            df.loc[i, "never"] = row.first
            df.loc[i, "frozen"] = row.first ^ frozen.choose(obs)[0]
            if row.contact >= 0:
                assert row.mn9 >= 0
                memory.contact(vector, row.mn9)
                if i < 4:
                    frozen.contact(vector, row.mn9)
            else:
                assert row.mn9 == -1
            g = path[path.episode == i+1]
            goals = np.stack([loop.sources(row.layout), loop.sources(1-row.layout)])
            pose = np.array([0., 0., 0., 1.])
            direction = 1
            low, walking = 0, True
            for t, r in enumerate(g.itertuples()):
                if t%2 == 0:
                    states = [loop.sense(pose, goal) for goal in goals]
                    diff = [r.diff1, r.diff4][row.chosen]
                    if diff:
                        direction = np.sign(diff)
                assert (*states[0], *states[1]) == (r.near1, r.right1, r.near4, r.right4)
                low = low+1 if r.count < 2 else 0
                walking = (walking and low < 2) or r.count >= 4
                assert r.direction == direction and walking == r.walking and r.ms == 50*(t+1)
                pose = np.array([r.x, r.y, r.yaw, r.up])
                d = np.linalg.norm(goals-pose[:2], axis=1)
                np.testing.assert_allclose(d, [r.d1, r.d4])
                if t+1 < len(g):
                    assert min(d) > 5
            assert row.contact == (int(d.argmin()) if min(d) <= 5 else -1)
            assert row.ms == r.ms and (row.contact >= 0 or r.ms == 2400)
            assert row.up == g.up.min()
        results.append(df)
    np.testing.assert_array_equal(*inputs)
    samples = inputs[0]
    assert samples.shape == (8, 2, 53)
    table = pd.DataFrame(samples.reshape(16, 53).astype(int),
                         columns=[f"orn_group_{i}" for i in range(53)])
    table.insert(0, "sample_order", np.tile([1, 2], 8))
    table.insert(0, "episode", np.repeat(np.arange(1, 9), 2))
    table.to_csv("docs/49zv-samples.csv", index=False)
    df = pd.concat(results, ignore_index=True)
    df["correct"] = df.contact == df.sugar
    df["taste_ok"] = (df.contact >= 0) & ((df.mn9 >= 30) == df.correct)
    df.to_csv("docs/49zv-results.csv", index=False)
    pd.concat(traces).to_csv("docs/49zv-traces.csv", index=False)
    print(df[["initial", "episode", "sugar", "chosen", "contact", "mn9", "correct", "taste_ok"]].to_string(index=False))
    acq = df[df.episode.between(2, 4)]
    rev = df[df.episode >= 6]
    controls = [(rev[k] == rev.sugar).sum() for k in ("never", "frozen")]
    wins = (rev.chosen == rev.sugar).sum()
    recovered = df[df.episode.between(5, 7)].groupby("initial").correct.any().all()
    print("taste", df.taste_ok.sum(), "acquisition", acq.correct.sum(), "reversal", rev.correct.sum(),
          "choices", wins, "controls", controls, "recovered", recovered, "up", df.up.min())
    print("pass", df[df.episode == 1].chosen.nunique() == 1 and df.taste_ok.sum() >= 14 and
          acq.correct.sum() >= 5 and rev.correct.sum() >= 5 and recovered and df.up.min() >= .8 and
          (wins-max(controls))/6 >= .25)


if __name__ == "__main__":
    report()
