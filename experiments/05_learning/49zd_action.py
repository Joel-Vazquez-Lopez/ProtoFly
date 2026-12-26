"""49zd. Open-loop locomotion after the 300 ms memory update."""
from importlib import import_module

import numpy as np
import pandas as pd

v = import_module("49zc_validate")
body = import_module("49z_body")
LIMITS = dict(speed=1., stopped=.10, turns=1., persistence=.05)


def measures(points):
    xy = points[..., 4:, :2]
    steps = np.linalg.norm(np.diff(xy, axis=-2), axis=-1)
    path = steps.sum(-1)
    distance = np.linalg.norm(xy[..., -1, :]-xy[..., 0, :], axis=-1)
    turning = abs(np.diff(np.unwrap(points[..., 3:, 2], axis=-1), axis=-1)) >= .1
    return dict(speed=path/.7, stopped=(steps < .05).mean(-1),
                turns=(turning[..., 1:] & ~turning[..., :-1]).sum(-1)/.7,
                persistence=np.divide(distance, path, out=np.zeros_like(path), where=path > 0))


def commands(w):
    drive = w[..., 2:, :].sum(-2)/8
    low = np.zeros(drive.shape[:-1], int)
    walk = np.ones(drive.shape, bool)
    for k in range(18):
        low = np.where(drive[..., k] < .25, low+1, 0)
        walk[..., k] = (walk[..., k-1] & (low < 2)) | (drive[..., k] >= .5)
    turn = np.clip(.4*(w[..., 0, :]-w[..., 1, :]), -1, 1)
    return walk[..., 4:], turn[..., 4:]


def difference(x):
    return v.pair(x[1], x[2])-v.pair(x[2], x[1])


def report(seeds, tag):
    points = body.load_points(seeds, tag)
    assert np.isfinite(points).all()
    for trial in points[1:]:
        np.testing.assert_array_equal(points[0, ..., :5, :], trial[..., :5, :])
    upright = points[..., 3].min()
    windows = np.stack([v.p.read(case, seeds, tag)[2] for case in v.CASES])
    walk, turn = commands(windows)
    dw, dt = difference(walk.astype(int)).any(-1), difference(turn).any(-1)
    print(tag, "upright", upright, "stop fraction by case", 1-walk.mean((1,2,3,4)),
          "changed walk, turn, either /", dw.size, dw.sum(), dt.sum(), (dw|dt).sum())
    for name, x in measures(points).items():
        d = difference(x)
        means = d.mean(0)
        limit = LIMITS[name]
        leak = (v.pair(x[2], x[1])-x[0]).mean((0, 1))
        seed = d.mean((1, 2))
        direction = np.sign(seed.mean())
        hits = (direction*seed > 0).sum()
        passed = (tag == "49zc" and upright >= .8 and hits == 10 and
                  (direction*means >= limit).all() and (abs(leak) < limit/2).all())
        yield [tag, name, *means.ravel(), *leak, (seed>0).sum(), (seed<0).sum(), bool(passed)]


if __name__ == "__main__":
    v.memory(*v.records("49zc", v.SEEDS, pd.read_csv(v.s.LOCK)["index"].to_numpy())[:2])
    sets = [(body.SEEDS, "49z"), (v.p.trials.TRANSFER_SEEDS, "49za"), (v.SEEDS, "49zc")]
    df = pd.DataFrame([row for args in sets for row in report(*args)],
                      columns="tag metric L1 L4 R1 R4 opposite_DM1 opposite_DM4 positive negative passed".split())
    print(df.round(4).to_string(index=False))
    df.to_csv("docs/49zd-test.csv", index=False)
