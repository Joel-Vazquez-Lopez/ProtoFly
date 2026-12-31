"""A63. Audit contacts, online forecasts and matched foot placement."""
import numpy as np
import pandas as pd
from touchdown import BASE, MODES, SEEDS, LEGS, path
from stance_report import audit as score


def load(seeds=SEEDS):
    data = {}
    for mode in MODES:
        for seed in seeds:
            with np.load(path(seed, mode)) as f:
                data.update({f"{seed}_{mode}_{k}": v for k, v in f.items()})
    return data


def record(data, seed, mode):
    key = f"{seed}_{mode}_"
    up = np.r_[data[key+"poses"][0, 6], data[key+"up"]]
    lost = np.flatnonzero(up < .8)
    limit = lost[0] if lost.size else len(up)
    walk = np.repeat(data[key+"control"][:, 3].astype(bool), 50)
    gait = np.r_[0, walk.cumsum()]
    ticks = np.flatnonzero(walk)
    lean = data[key+"lean"]
    np.testing.assert_allclose(up**2+(lean**2).sum(axis=1), 1., atol=1e-9, rtol=0)
    counts = data[key+"contacts"]
    assert np.all(counts[:, :, 0] >= counts[:, :, 1])
    ground, tarsus = (counts[:, :, i] > 0 for i in [0, 1])
    transitions = np.argwhere(ground[1:] & ~ground[:-1])+[1, 0]
    touches = data[key+"touches"]
    np.testing.assert_array_equal(touches[:, :2], transitions)
    coords = {(int(t), int(l)): xy for t, l, *xy in touches}
    ev = data[key+"events"]
    assert np.isfinite(ev).all() and (abs(ev[:, 7:]) <= .08).all()
    timing, cycles, attempts = [], [], []
    for leg, name in enumerate(LEGS):
        origin = 60 if leg in (0, 2, 4) else 10
        on = transitions[transitions[:, 1]==leg, 0]
        for t in on:
            timing.append([seed, mode, name, t, (gait[t]-origin)%100, walk[t-1], tarsus[t, leg], t<limit])
        for a in range(origin, len(ticks), 100):
            i = ticks[a]
            if a+100 > len(ticks):
                cycles.append([seed, mode, name, i, False, i<limit, -1, -1, -1])
                continue
            j = ticks[a+99]+1
            air = np.flatnonzero(~ground[i:j, leg])
            off = i+air[0] if len(air) else -1
            returns = on[(on>off) & (on<=j)] if off>=0 else []
            t = returns[0] if len(returns) else -1
            cycles.append([seed, mode, name, i, True, j<limit, off, t, gait[t]-a if t>=0 else -1])
        rows = ev[ev[:, 2]==leg]
        times = ticks[origin+10::100]
        np.testing.assert_array_equal(rows[:, 0], times[~ground[times, leg]])
        xs, ys = [], []
        for row in rows:
            t, phase, _, n = row[:4].astype(int)
            assert phase == gait[t] and n == len(xs)
            x = np.r_[1., lean[t], 5*(lean[t]-lean[t-5])]
            if n:
                # Independently refit from all observed contacts to date.
                X = np.array(xs)
                change = x @ np.linalg.solve(np.eye(5)+X.T@X, X.T@np.array(ys))
                prediction = lean[t]+change/max(1., np.linalg.norm(change)/.30)
            else:
                prediction = lean[t]
            assert np.max(abs(prediction-row[4:6])) < 1e-9
            target = prediction if mode=="forecast" else lean[t]
            mag = np.linalg.norm(target)
            act = mode!="blend" and up[t]>0 and mag>=.15
            assert act == bool(row[6]) == bool(row[7:].any())
            upcoming = on[(on>t) & (on<=t+90)]
            land = upcoming[0] if len(upcoming) else -1
            xy = [np.nan]*2
            now_err = pred_err = np.nan
            if land>=0:
                xy = coords[land, leg]
                now_err = np.linalg.norm(lean[land]-lean[t])
                pred_err = np.linalg.norm(lean[land]-prediction)
                xs.append(x)
                ys.append(lean[land]-lean[t])
            attempts.append([seed, mode, name, t, phase, n, act, *lean[t], *prediction,
                             *(target/max(mag, 1e-12)), land, *xy, now_err, pred_err,
                             t<limit, 0<=land<limit, t+90<=12000])
    return timing, cycles, attempts


def analyze(data, seeds=SEEDS):
    rec = [record(data, s, m) for s in seeds for m in MODES]
    cols = ["seed mode leg ms phase walking tarsus before",
            "seed mode leg start complete before air touchdown return_phase",
            "seed mode leg ms phase n act lean_x lean_y forecast_x forecast_y dx dy landing x y present_error forecast_error before valid full_window"]
    timing, cycles, a = [pd.DataFrame([r for part in rec for r in part[i]], columns=c.split())
                         for i, c in enumerate(cols)]
    keys = ["seed", "leg", "ms"]
    base = a[a["mode"]=="blend"]
    q = base[base.valid].copy()
    q["latency"] = q.landing-q.ms
    p = a[a.act].merge(base[keys+["valid", "x", "y"]], on=keys, how="left", suffixes=("", "_base"))
    p["paired"] = p.valid & (p.valid_base==True)
    p["shift"] = ((p.x-p.x_base)*p.dx+(p.y-p.y_base)*p.dy).where(p.paired)
    summaries = []
    for group in ["leg", "seed"]:
        for label, h in q.groupby(group):
            summaries.append([group, str(label), len(h), h.latency.median(), h.present_error.mean(),
                              h.forecast_error.mean(), 1-h.forecast_error.mean()/h.present_error.mean()])
    err = pd.DataFrame(summaries, columns="group label count median_ms present forecast gain".split())
    legs = []
    for mode in MODES:
        for leg in LEGS:
            h = timing[(timing["mode"]==mode) & (timing.leg==leg) & timing.before]
            c = cycles[(cycles["mode"]==mode) & (cycles.leg==leg)]
            u = c[c.complete & c.before]
            returned = u.loc[u.return_phase>=0, "return_phase"]
            v = a[(a["mode"]==mode) & (a.leg==leg) & a.before]
            land = v[v.valid]
            legs.append([mode, leg, len(h), h.tarsus.sum(), (~h.walking).sum(),
                         len(u), (~c.complete).sum(), (c.complete & ~c.before).sum(),
                         (u.air<0).sum(), ((u.air>=0) & (u.touchdown<0)).sum(),
                         len(returned), *returned.quantile([.25, .5, .75]).values,
                         len(v), len(land), (land.landing-land.ms).median()])
    stats = pd.DataFrame(legs, columns=("mode leg contacts tarsal stopped complete incomplete excluded "
                         "never_air no_return returns q25 median q75 decisions observed latency").split())
    # Descriptive comparison of contact time with the commanded excursion.
    matched = p[p.paired].copy()
    matched["window"] = np.where(matched.landing-matched.ms < 30, "swing", "stance_or_later")
    matched["positive"] = matched["shift"] > 0
    windows = matched.groupby(["mode", "window", "leg"], as_index=False).agg(
        count=("shift", "size"), median_mm=("shift", "median"), positive=("positive", "sum"))
    return dict(contacts=timing, cycles=cycles, decisions=a, errors=err, placement=p,
                legs=stats, windows=windows)


def report(data):
    d, e, g = score(data, MODES)
    d["upright_pause"] = d.upright & d.pause
    for mode in MODES:
        mask = (g.panel=="A59") & (g.criterion=="pause") & (g["mode"]==mode)
        g.loc[mask, "observed"] = d.loc[d["mode"]==mode, "upright_pause"].sum()
    g["passed"] = g.observed >= g.required
    return dict(histories=d, epochs=e, gates=g, **analyze(data))


def summary(frames):
    a = frames["decisions"]
    q = a[(a["mode"]=="blend") & a.valid]
    print(len(q), q.present_error.mean(), q.forecast_error.mean(), 1-q.forecast_error.mean()/q.present_error.mean())
    print(frames["errors"].round(4).to_string(index=False))
    for mode, h in frames["placement"].groupby("mode"):
        s = h[h.paired]
        print(mode, len(h), (h.landing<0).sum(), len(s), s.seed.nunique(),
              s["shift"].median(), (s["shift"]>0).sum(), (s["shift"]>0).mean())


if __name__ == "__main__":
    data = load()
    frames = report(data)
    for mode in MODES:
        np.savez_compressed(BASE+mode+".npz", **{k:v for k,v in data.items() if k.split("_")[1]==mode})
    for name, df in frames.items():
        df.to_csv(BASE+name+".csv", index=False)
    summary(frames)
    g, d = frames["gates"], frames["histories"]
    print(g[g.panel=="A59"].round(4).to_string(index=False))
    print(d.groupby("mode").speed.median(), d.groupby("mode").full.sum())
    print(d[(~d.upright) | d.seed.isin([657001, 657014])].round(4).to_string(index=False))
