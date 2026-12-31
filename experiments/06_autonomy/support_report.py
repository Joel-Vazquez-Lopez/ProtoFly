"""Reconstruct A64 requests and compare support and placement in matched histories."""
import numpy as np
import pandas as pd
from support import BASE, MODES, SEEDS, LEGS, path
from stance_report import audit as score


def load(seeds=SEEDS):
    data = {}
    for mode in MODES:
        for seed in seeds:
            with np.load(path(seed, mode)) as f:
                data.update({f"{seed}_{mode}_{k}": v for k, v in f.items()})
    return data


def confirmed(sensor, weight):
    loaded = (sensor[:, :, 1]>0) & (sensor[:, :, 2]-40*sensor[:, :, 3]>=.1*weight)
    valid = np.zeros_like(loaded)
    valid[2:] = loaded[:-2] & loaded[1:-1] & loaded[2:]
    return valid


def ramp(z):
    v = np.clip(z/5, 0., 1.)
    return v*v*(3-2*v)


def measure(data, seed, mode, *, gradual_grip=False):
    k = f"{seed}_{mode}_"
    up = np.r_[data[k+"poses"][0, 6], data[k+"up"]]
    lost = np.flatnonzero(up < .8)
    limit = lost[0] if lost.size else len(up)
    walk = np.repeat(data[k+"control"][:, 3].astype(bool), 50)
    gait = np.r_[0, walk.cumsum()]
    ticks = np.flatnonzero(walk)
    lean, gains, sensor, ev, weight = [data[k+key] for key in ("lean", "gains", "sensor", "events", "weight")]
    assert np.isfinite(sensor).all() and np.isfinite(ev).all()
    assert np.all(sensor[:, :, 0] >= sensor[:, :, 1])
    if gradual_grip:
        assert ((sensor[:, :, 3]>=0) & (sensor[:, :, 3]<=1)).all()
    else:
        assert np.isin(sensor[:, :, 3], [0, 1]).all()
    np.testing.assert_allclose(up**2+(lean**2).sum(axis=1), 1., atol=1e-9, rtol=0)
    assert (np.abs(ev[:, 6:])<=.08).all() and ev[:, 6:].any(axis=1).all()
    ok = confirmed(sensor, weight)
    ground = sensor[:, :, 0]>0
    expected = np.zeros_like(gains)
    rows = []
    for leg, name in enumerate(LEGS):
        events = ev[ev[:, 2]==leg]
        times = ticks[20 if leg in (1, 3, 5) else 70::100]
        eligible = ~ground[times, leg] & (up[times]>0) & (np.linalg.norm(lean[times], axis=1)>=.15)
        np.testing.assert_array_equal(events[:, 0], times[eligible])
        for e in events:
            t, phase = e[:2].astype(int)
            assert gait[t]==phase
            end = min(len(up), np.searchsorted(gait, phase+81))
            age = gait[t:end]-phase
            contact = np.flatnonzero(ground[t:end, leg])
            support = np.flatnonzero(ok[t:end, leg])
            hit = contact[0] if len(contact) else -1
            hold = support[0] if len(support) else -1
            release = -1
            if mode=="original":
                curve = ramp(np.minimum(age, 30-age))
                if hit>=0:
                    curve[hit+1:] = 0
            else:
                release = np.searchsorted(age, 75 if mode=="load" else 50)
                if mode=="load" and hold>=0:
                    release = min(release, hold)
                curve = ramp(age)
                if release<len(age) and t+release<12000:
                    assert e[3]==t+release and e[4]==gait[t+release]
                    assert abs(e[5]-curve[release])<1e-9
                    curve[release:] = curve[release]*ramp(5-(age[release:]-age[release]))
                else:
                    assert e[3]==-1
                    release = -1
            expected[t:end, leg] = curve
            valid = t<limit and t+75<len(up)
            success = valid and 0<=hold<=75 and t+hold<limit
            xy = sensor[t+hold, leg, 4:] if success else [np.nan, np.nan]
            gain = gains[t+hold, leg] if success else np.nan
            direction = lean[t]/np.linalg.norm(lean[t])
            rows.append([seed, mode, name, t, phase, limit if limit<len(up) else -1, valid,
                         hit if 0<=hit<=75 else -1, hold if 0<=hold<=75 else -1, success,
                         gain, success and gain>0, release, mode=="load" and release>=0 and
                         age[release]>=75 and hold!=release, *direction, *xy])
    np.testing.assert_allclose(expected, gains, atol=1e-10, rtol=0)
    np.testing.assert_allclose(np.diff(gains, axis=0)[~walk], 0, atol=1e-10)
    return rows


def analyze(data, seeds=SEEDS):
    rows = [r for s in seeds for m in MODES for r in measure(data, s, m)]
    a = pd.DataFrame(rows, columns=("seed mode leg ms gait_ms loss_ms eligible touch_ms support_ms success "
                                    "gain retained release_ms timeout dx dy x y").split())
    base = a[(a["mode"]=="original") & a.success]
    keys = ["seed", "leg", "ms"]
    pairs = a[(a["mode"]!="original") & a.success].merge(base[keys+["x","y","support_ms"]], on=keys,
                                                          suffixes=("", "_base"), validate="many_to_one")
    pairs["shift"] = (pairs.x-pairs.x_base)*pairs.dx+(pairs.y-pairs.y_base)*pairs.dy
    pairs["late"] = pairs.support_ms>=30
    stats = []
    for mode in MODES:
        b = a[(a["mode"]==mode) & a.eligible]
        for name in ["all", *LEGS]:
            h = b if name=="all" else b[b.leg==name]
            s = h[h.success]
            late = s[s.support_ms>=30]
            stats.append([mode, name, len(h), (h.touch_ms>=0).sum(), len(s), h.success.mean(),
                          s.support_ms.median(), s.retained.sum(), s.retained.mean(), len(late),
                          late.retained.mean(), h.timeout.sum()])
    stats = pd.DataFrame(stats, columns=("mode leg requests touches supported rate median_ms retained "
                                         "retained_rate late late_retained_rate timeouts").split())
    return dict(requests=a, pairs=pairs, support=stats)


def report(data):
    d, e, g = score(data, MODES)
    d["upright_pause"] = d.upright & d.pause
    for mode in MODES:
        mask = (g.panel=="A59") & (g.criterion=="pause") & (g["mode"]==mode)
        g.loc[mask, "observed"] = d.loc[d["mode"]==mode, "upright_pause"].sum()
    g["passed"] = g.observed >= g.required
    return dict(histories=d, epochs=e, gates=g, **analyze(data))


def summary(frames):
    print(frames["support"].query('leg=="all"').round(4).to_string(index=False))
    for mode, h in frames["pairs"].groupby("mode"):
        for p in (h, h[h.late]):
            print(mode, len(p), p.seed.nunique(), p["shift"].median(), (p["shift"]>0).sum(), (p["shift"]>0).mean())


if __name__=="__main__":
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
