"""Reconstruct A61 reaction loads, paired controls and mechanical gates."""
import numpy as np
import pandas as pd
from scipy.spatial import ConvexHull, QhullError
from leg_reflex import BASE, MODES, SEEDS, LEGS, path
from stance_report import audit as score

ALL = ("blend", "ramp", *MODES)
FALLS = pd.read_csv("docs/phase2-a60-falls.csv")
STABLE = [s for s in SEEDS if s != 657014]


def supported(xy):
    if len(xy) < 3 or np.linalg.matrix_rank(xy-xy[0]) < 2:
        return False
    try:
        # Points already expressed relative to the projected mass centre.
        return np.all(ConvexHull(xy).equations[:, 2] <= 1e-9)
    except QhullError:
        return False


def window(data, seed, mode, end):
    key = f"{seed}_{mode}_"
    samples, points = (data[key+k] for k in ("samples", "points"))
    def select(a):
        return a[(a[:, 0] >= end-50) & (a[:, 0] < end)]
    s, p = select(samples), select(points)
    np.testing.assert_array_equal(s[:, 0], np.arange(end-50, end))
    i = p[:, 0].astype(int)-(end-50)
    leg = p[:, 1].astype(int)
    arm = p[:, 2:5]-s[i, 1:4]
    force = p[:, 5:8]
    moment = np.cross(arm, force)+p[:, 8:11]
    load = np.zeros((50, 6, 6))
    np.add.at(load, (i, leg), np.c_[force, moment])
    np.testing.assert_allclose(load.reshape(50, -1), s[:, 4:], atol=1e-9)
    outside = np.mean([not supported(arm[i == k, :2]) for k in range(50)])
    net = load.sum(axis=1)
    norm = np.linalg.norm
    mag = norm(load[:, :, 3:5], axis=2).sum(axis=0)
    meta = dict(seed=seed, mode=mode, end_ms=end)
    legs = []
    for j, name in enumerate(LEGS):
        seen = leg == j
        xy = arm[seen, :2].mean(axis=0) if seen.any() else [np.nan]*2
        legs.append(dict(**meta, leg=name, contact_ms=len(np.unique(i[seen])),
                         x=xy[0], y=xy[1], vertical=load[:, j, 2].mean(),
                         shear=norm(load[:, j, :2], axis=1).mean(), moment_sum=mag[j]))
    return dict(**meta, outside=outside, shear=norm(net[:, :2], axis=1).mean(),
                vertical=net[:, 2].mean(), peak=norm(net[:, 3:5], axis=1).max(),
                dominant=LEGS[np.argmax(mag)]), legs


def diagnose(data):
    events, windows, legs = [], [], []
    for event in FALLS.itertuples():
        rows = []
        end = event.unstable_ms
        for seed, mode in [(event.seed, event.mode)]+[(s, "blend") for s in STABLE]:
            w, l = window(data, seed, mode, end)
            rows.append(w)
            legs.extend(l)
        windows.extend(rows)
        med = pd.DataFrame(rows[1:])[["outside", "shear", "vertical", "peak"]].median()
        w = rows[0]
        events.append(dict(**w, **med.add_prefix("median_").to_dict(),
                           placement=w["outside"] >= med.outside+.20,
                           high_shear=w["shear"] > 2*med.shear, torque=w["peak"] > 2*med.peak))
    return dict(falls=pd.DataFrame(events), windows=pd.DataFrame(windows), legs=pd.DataFrame(legs))


def verify(data, seed):
    local = f"{seed}_local_"
    records = data[local+"records"]
    axis = records[:, :2]
    m = records[:, 2:].reshape(12000, 6, 2)
    proj = (axis[:, None, :]*m).sum(axis=2)
    denom = np.maximum(.1, np.linalg.norm(axis, axis=1))*np.linalg.norm(m, axis=2).sum(axis=1)
    expected = 1-.6*np.maximum(proj, 0)/np.where(denom > 0, denom, 1)[:, None]
    means = {}
    for mode in MODES:
        key = f"{seed}_{mode}_"
        t, scale = data[key+"targets"], data[key+"scales"]
        if mode == "uniform":
            expected = np.repeat(expected.mean(axis=1, keepdims=True), 6, axis=1)
        np.testing.assert_allclose(t, expected, atol=1e-10, rtol=0)
        walking = np.repeat(data[key+"control"][:, 3].astype(bool), 50)
        prev = np.vstack([np.ones(6), scale[:-1]])
        smooth = np.where(walking[:, None], t+(prev-t)*np.exp(-.1), prev)
        np.testing.assert_allclose(scale, smooth, atol=1e-10, rtol=0)
        np.testing.assert_allclose(scale.mean(axis=1), data[local+"scales"].mean(axis=1),
                                   atol=1e-10, rtol=0)
        means[seed, mode] = scale[walking].mean()
    return means


def audit(data):
    means = {}
    for seed in SEEDS:
        means.update(verify(data, seed))
    d, e, g = score(data, MODES)
    d["mean_scale"] = [means[s, m] for s, m in zip(d.seed, d["mode"])]
    d["upright_pause"] = d.upright & d.pause
    # Descriptive follow-up to the first observed intervention fall.
    # Preserve the last 50 completed scale samples before threshold crossing.
    for row in d.itertuples():
        key = f"{row.seed}_{row.mode}_"
        hit = np.flatnonzero(data[key+"up"] < .8)
        d.loc[row.Index, "first_loss_ms"] = hit[0]+1 if len(hit) else np.nan
        for j, leg in enumerate(LEGS):
            d.loc[row.Index, "before_"+leg] = (data[key+"scales"][max(0, hit[0]-50):hit[0], j].mean()
                                               if len(hit) else np.nan)
    for mode in MODES:
        mask = (g.panel == "A59") & (g.criterion == "pause") & (g["mode"] == mode)
        g.loc[mask, "observed"] = d.loc[d["mode"] == mode, "upright_pause"].sum()
    g["passed"] = g.observed >= g.required
    return dict(histories=d, epochs=e, gates=g, **diagnose(data))


if __name__ == "__main__":
    data = {}
    for mode in ALL:
        group = {}
        for seed in (sorted(FALLS.seed.unique()) if mode == "ramp" else SEEDS):
            with np.load(path(seed, mode)) as f:
                group.update({f"{seed}_{mode}_{k}": v for k, v in f.items()})
        data.update(group)
        np.savez_compressed(BASE+mode+".npz", **group)
    frames = audit(data)
    for name, frame in frames.items():
        frame.to_csv(BASE+name+".csv", index=False)
    for name in ("falls", "gates"):
        print(frames[name].round(4).to_string(index=False))
    d = frames["histories"]
    print(d.groupby("mode")[["speed", "mean_scale"]].median())
    print(d.groupby("mode")[["full", "early", "late", "upright_pause"]].sum())
    print(d[(~d.upright) | (d.seed == 657014)].round(4).to_string(index=False))
