"""49z. Physical preservation and paired direction tests using the unchanged 49s gait."""
import argparse
from importlib import import_module

import numpy as np

policy = import_module("49z_policy")
SEEDS = policy.SEEDS[6:]
NAMES = ("baseline", "local_DM1", "local_DM4")


def simulate(seeds=SEEDS, tag="49z"):
    body = import_module("49s_body")
    model = body.build_sim()
    params = np.load("results/exp42c_best.npy")
    for condition in NAMES:
        for sd in seeds:
            path = policy.RESULTS / f"exp{tag}_body_{condition}_{sd}.npz"
            with np.load(policy.RESULTS / f"exp{tag}_{condition}_{sd}.npz") as r:
                assert r["seed"] == sd
                windows = r["windows"]
            if path.exists():
                with np.load(path) as old:
                    np.testing.assert_array_equal(old["windows"], windows)
                    np.testing.assert_array_equal(old["gait"], params)
                continue
            points = np.array([[body.trajectory(model, params, trial) for trial in side]
                               for side in windows])
            assert points.shape == (2, 2, 19, 4) and np.isfinite(points).all()
            tmp = path.with_suffix(".tmp.npz")
            np.savez_compressed(tmp, points=points, windows=windows, seed=sd, gait=params)
            tmp.replace(path)
            print(condition, sd, "saved", flush=True)


def load_points(seeds=SEEDS, tag="49z"):
    rows = []
    for condition in NAMES:
        series = []
        for sd in seeds:
            with np.load(policy.RESULTS / f"exp{tag}_body_{condition}_{sd}.npz") as r:
                assert r["seed"] == sd
                np.testing.assert_array_equal(r["gait"], np.load("results/exp42c_best.npy"))
                with np.load(policy.RESULTS / f"exp{tag}_{condition}_{sd}.npz") as source:
                    np.testing.assert_array_equal(source["windows"], r["windows"])
                series.append(r["points"])
        rows.append(series)
    return np.array(rows)


def metrics(points):
    # condition, seed, source side, odour, time, coordinate
    yaw = np.unwrap(points[..., 2], axis=-1)
    signed = (yaw[..., -1] - yaw[..., 0]) * np.array([[1], [-1]])
    paths = np.linalg.norm(np.diff(points[..., :2], axis=-2), axis=-1).sum(axis=-1)
    up = points[..., 1:, 3].min(axis=-1)
    wins = (signed > 0).sum(axis=1)
    passed = ((wins >= 5) & (signed.mean(axis=1) >= .10) &
              (paths.mean(axis=1) >= 5) & (up.min(axis=1) >= .8))
    return signed, paths, up, passed


def transfer(signed):
    diff = np.stack([signed[1+j,:,:,j] - signed[2-j,:,:,j] for j in (0,1)])
    gate = ((diff.mean(axis=(1,2)) >= .1) & ((diff > 0).sum(axis=(1,2)) >= 10)
            & (diff.mean(axis=1) > 0).all(axis=1))
    return diff, gate


def report(seeds=SEEDS, tag="49z"):
    signed, paths, up, passed = metrics(load_points(seeds, tag))
    for k, condition in enumerate(NAMES):
        for o, odour in enumerate(("DM1", "DM4")):
            for j, side in enumerate("LR"):
                sel = (k, slice(None), j, o)
                angles = signed[sel]
                values = ", ".join(f"{n:+.2f}" for n in angles)
                print(f"| {condition} | {odour} {side} | {values} | {angles.mean():+.3f} | "
                      f"{(angles>0).sum()}/6 | {paths[sel].mean():.2f} | {up[sel].min():.3f} | "
                      f"{'pass' if passed[k,j,o] else 'fail'} |")
    print("preservation", passed[1:].all())
    diff, gate = transfer(signed)
    for o in (0, 1):
        print(("DM1", "DM4")[o], "matched - opposite", diff[o].mean(),
              "L/R", diff[o].mean(axis=0), "positive", (diff[o]>0).sum(), "pass", gate[o])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report-only", action="store_true")
    parser.add_argument("--transfer", action="store_true")
    args = parser.parse_args()
    settings = (policy.trials.TRANSFER_SEEDS, "49za") if args.transfer else (SEEDS, "49z")
    if not args.report_only:
        simulate(*settings)
    report(*settings)
