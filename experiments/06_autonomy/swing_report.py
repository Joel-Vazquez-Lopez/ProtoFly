"""A62. Reconstruct the prediction and placement tests from body archives."""
import numpy as np
import pandas as pd
from swing import BASE, MODES, SEEDS, path
from stance_report import audit as score


def signals(data, seed, mode):
    k = f"{seed}_{mode}_"
    up = np.r_[data[k+"poses"][0, 6], data[k+"up"]]
    walking = np.repeat(data[k+"control"][:, 3].astype(bool), 50)
    loss = np.flatnonzero(up < .8)
    limit = loss[0] if len(loss) else len(up)
    trend = np.zeros(len(up), int)
    delta = up[:-5]-up[5:]
    trend[5:] = (delta >= .002).astype(int)-(delta <= -.002).astype(int)
    eligible = (up > 0) & (1-up**2 >= .15**2)
    trend[~eligible] = 0
    return up, walking, limit, trend, eligible


def predict(data, seed):
    up, walking, limit, trend, _ = signals(data, seed, "blend")
    # Include the onset of a fall as a possible future outcome.
    t = np.flatnonzero(np.lib.stride_tricks.sliding_window_view(walking, 5).all(axis=1))
    t = t[t < limit]
    rows = []
    for sign, label in [(1, "tipping"), (-1, "recovering")]:
        i = t[trend[t] == sign]
        hits = sign*(up[i]-up[i+5]) > 0
        rows.append([seed, label, len(i), hits.sum()])
    return rows


def events(data, seed, mode):
    up, walking, limit, trend, eligible = signals(data, seed, mode)
    k = f"{seed}_{mode}_"
    a = data[k+"events"]
    t, phase, leg, air, state, act = a[:, :6].astype(int).T
    np.testing.assert_array_equal(phase, np.repeat(np.arange(30, walking.sum(), 50), 3))
    np.testing.assert_array_equal(t, np.flatnonzero(walking)[phase])
    expected = np.where(phase%100==30, np.resize([1, 3, 5], len(t)), np.resize([0, 2, 4], len(t)))
    np.testing.assert_array_equal(leg, expected)
    np.testing.assert_array_equal(state, trend[t])
    use = air.astype(bool) & eligible[t] & ((mode=="tilt") | ((mode=="trend") & (state==1)))
    np.testing.assert_array_equal(act, use)
    assert (np.abs(a[:, 11:]) <= .08).all() and (a[~use, 11:] == 0).all()
    assert (np.linalg.norm(a[use, 11:], axis=1) > 0).all()
    land = a[:, 8].astype(int)
    seen = land >= 0
    assert (air[seen] == 1).all() and ((land[seen]-t[seen] > 0) & (land[seen]-t[seen] <= 30)).all()
    assert np.isfinite(a[seen, 9:11]).all()
    return pd.DataFrame(dict(seed=seed, mode=mode, ms=t, gait_ms=phase, leg=leg, airborne=air,
                             state=state, act=act, dx=a[:, 6], dy=a[:, 7], landing_ms=land,
                             x=a[:, 9], y=a[:, 10], before=t<limit, landed=seen & (land<limit)))


def audit(data, seeds=SEEDS):
    rows, shifts = [], []
    for seed in seeds:
        rows.extend(predict(data, seed))
        b = events(data, seed, "blend")
        for mode in MODES[1:]:
            a = events(data, seed, mode)
            np.testing.assert_array_equal(a[["ms", "gait_ms", "leg"]], b[["ms", "gait_ms", "leg"]])
            a["base_air"] = b.airborne
            a["base_before"] = b.before
            a["base_landing"] = b.landing_ms
            a["paired"] = (a.act==1) & a.landed & b.landed
            a["shift"] = ((a.x-b.x)*a.dx+(a.y-b.y)*a.dy).where(a.paired)
            shifts.append(a[a.act==1])
    p = pd.DataFrame(rows, columns="seed state samples hits".split())
    f = pd.concat(shifts, ignore_index=True)
    return p, f


def report(data):
    p, f = audit(data)
    d, e, g = score(data, MODES)
    d["upright_pause"] = d.upright & d.pause
    for mode in MODES:
        mask = (g.panel=="A59") & (g.criterion=="pause") & (g["mode"]==mode)
        g.loc[mask, "observed"] = d.loc[d["mode"]==mode, "upright_pause"].sum()
    g["passed"] = g.observed >= g.required
    # Descriptive timing and coverage diagnostics, separate from the gates.
    counts = []
    for mode in MODES:
        for seed in SEEDS:
            a = events(data, seed, mode)
            _, _, _, _, eligible = signals(data, seed, mode)
            a = a[a.before & (a.airborne==1) & eligible[a.ms.to_numpy()]]
            for state in (-1, 0, 1):
                q = a[a.state==state]
                counts.append([seed, mode, state, len(q), q.act.sum(), q.landed.sum()])
    timing = pd.DataFrame(counts, columns="seed mode state eligible adjusted landed_before_loss".split())
    coverage = []
    for (mode, leg), a in f[f.before].groupby(["mode", "leg"]):
        s = a[a.paired]
        latency = a.loc[a.landed, "landing_ms"]-a.loc[a.landed, "ms"]
        coverage.append([mode, leg, len(a), len(latency), (latency<=5).sum(), (latency>=25).sum(),
                         len(s), s["shift"].median(), (s["shift"]>0).sum()])
    legs = pd.DataFrame(coverage, columns="mode leg attempts seen early late paired median_mm positive".split())
    return dict(prediction=p, placement=f, histories=d, epochs=e, gates=g, timing=timing, legs=legs)


def summary(p, f):
    totals = p.groupby("state")[["samples", "hits"]].sum()
    print(totals.assign(accuracy=totals.hits/totals.samples))
    for mode, a in f.groupby("mode"):
        s = a[a.paired]
        print(mode, "attempts, missing, pairs, histories, median, positive, fraction",
              len(a), (a.landing_ms<0).sum(), len(s), s.seed.nunique(), s["shift"].median(),
              (s["shift"]>0).sum(), (s["shift"]>0).mean())


if __name__ == "__main__":
    data = {}
    for mode in MODES:
        group = {}
        for seed in SEEDS:
            with np.load(path(seed, mode)) as f:
                group.update({f"{seed}_{mode}_{k}": v for k, v in f.items()})
        data.update(group)
        np.savez_compressed(BASE+mode+".npz", **group)
    frames = report(data)
    for name, df in frames.items():
        df.to_csv(BASE+name+".csv", index=False)
    summary(frames["prediction"], frames["placement"])
    g, d = frames["gates"], frames["histories"]
    print(g[g["mode"]!="blend"].round(4).to_string(index=False))
    print(d.groupby("mode").speed.median(), d.groupby("mode").full.sum())
    print(d[(~d.upright) | d.seed.isin([657001, 657014])].round(4).to_string(index=False))
