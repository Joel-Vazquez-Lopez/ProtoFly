"""49zi. Act only after sampling, without stimulus or reward labels."""
import argparse
from importlib import import_module

import numpy as np

INPUT = "results/exp49zh_decisions.npz"
OUTPUT = "results/exp49zi_points.npz"


def target(left, matched, blind):
    return (1 if left else -1)*(.8 if matched and not blind else .2)


def walking_key(walk):
    # The gait only consumes the binary walking state.
    state, low = True, 0
    key = []
    for total in walk.sum(0):
        low = low+1 if total < 2 else 0
        state = (state and low < 2) or total >= 4
        key.append(bool(state))
    return tuple(key)


def simulate():
    gait = import_module("49s_body")
    model = gait.build_sim()
    params = np.load("results/exp42c_best.npy")
    with np.load(INPUT) as data:
        left, matched, walk = data["left"], data["matched"], data["walk"]
        branch = str(data["branch"])
    points = np.empty((2, *left.shape, 19, 4))
    cache = {}
    for blind in (0, 1):
        for i in np.ndindex(left.shape):
            steering = target(left[i], matched[i], blind)
            key = steering, walking_key(walk[i])
            if key not in cache:
                windows = np.vstack((np.zeros((2, 18)), walk[i]))
                cache[key] = gait.trajectory(model, params, windows, steering=steering)
            points[(blind, *i)] = cache[key]
    assert np.isfinite(points).all()
    print(branch, len(cache), "unique physical inputs for", 2*left.size, "observations")
    np.savez_compressed(OUTPUT, points=points, branch=branch, left=left, matched=matched, walk=walk, gait=params)


def progress(points):
    # The last two trial axes are source side and odour.
    angle = points[..., 0, 2] + np.array([[1], [-1]]) * np.pi/2
    goal = points[..., 0, :2]+15*np.stack((np.cos(angle), np.sin(angle)), axis=-1)
    return 15-np.linalg.norm(goal-points[..., -1, :2], axis=-1)


def report(mixed=False):
    import pandas as pd
    h = import_module("49zh_active")
    body = import_module("49z_body")
    pair = h.v.pair
    with np.load(INPUT) as data, np.load(OUTPUT) as r:
        for k in data.files:
            np.testing.assert_array_equal(data[k], r[k])
        np.testing.assert_array_equal(r["gait"], np.load("results/exp42c_best.npy"))
        pts = r["points"]
    seeds = import_module("49zk_mixed").SEEDS if mixed else h.SEEDS
    assert pts.shape == (2, 3, 10, 2, 2, 19, 4)
    contrasts, gains = [], []
    rows = []
    for blind, points in enumerate(pts):
        yaw, path, up, _ = body.metrics(points)
        def split(x):
            return x[0], pair(x[1], x[2]), pair(x[2], x[1])
        base, match, opposite = split(yaw)
        contrasts.append(match-opposite)
        print("blind", blind, "mean yaw baseline matched opposite", np.round(np.stack(split(yaw)).mean(1), 3))
        print("correct", (np.stack(split(yaw)) > 0).sum(1), "min mean path", path.mean(1).min(), "up", up.min())
        distance = progress(points)
        _, pm, po = split(distance)
        gains.append(pm-po)
        print("progress baseline matched opposite", np.stack(split(distance)).mean(1))
        if not blind:
            closer = pm.mean(0).min() > 0
        for label, y, length, z, pr in zip(("baseline", "matched", "opposite"), split(yaw), split(path), split(up), split(distance)):
            for seed, side, o in np.ndindex(y.shape):
                i = seed, side, o
                rows.append([blind, label, seeds[seed], "LR"[side], h.p.trials.OD[o], y[i], length[i], z[i], pr[i]])
        if not blind:
            ok = ((match > 0).sum(0).min() >= 9 and path.mean(1).min() >= 5 and up.min() >= .8)
    d, control = contrasts
    wins = (d.mean((1, 2)) > 0).sum()
    print("advantage, positives, seed wins, blind", d.mean(0), (d > 0).sum(0), wins, control.mean(0))
    print("pass", ok and d.mean(0).min() >= .1 and (d > 0).sum(0).min() >= 8 and
          wins >= 9 and abs(control.mean(0)).max() < .1)
    gain, null = gains
    wins = (gain.mean((1, 2)) > 0).sum()
    print("gain, positives, seed wins, blind", gain.mean(0), (gain > 0).sum(0), wins, null.mean(0))
    print("distance pass", closer and gain.mean(0).min() >= 1 and (gain > 0).sum(0).min() >= 8 and
          wins >= 9 and abs(null.mean(0)).max() < 1)
    pd.DataFrame(rows, columns="blind condition seed side odour signed_yaw path min_up progress".split()).to_csv(
        "docs/49zk-body.csv" if mixed else "docs/49zi-body.csv", index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", action="store_true")
    parser.add_argument("--mixed", action="store_true")
    args = parser.parse_args()
    if args.mixed:
        INPUT = "results/exp49zk_decisions.npz"
        OUTPUT = "results/exp49zk_points.npz"
    if args.report:
        report(args.mixed)
    else:
        simulate()
