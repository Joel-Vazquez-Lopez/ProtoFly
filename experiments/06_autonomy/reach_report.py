"""Reconstruct A65 control, compare vertical clearance and sustained support."""
import numpy as np
import pandas as pd
from reach import BASE, MODES, SEEDS, LEGS, path
from support_report import confirmed, ramp, measure as horizontal
from stance_report import audit as score


def load(seeds=SEEDS):
    data = {}
    for mode in MODES:
        for seed in seeds:
            with np.load(path(seed, mode)) as f:
                data.update({f"{seed}_{mode}_{k}": v for k, v in f.items()})
    return data


def measure(data, seed, mode):
    k = f"{seed}_{mode}_"
    # All three arms have the A64 original horizontal response.
    horizontal({key.replace(k, f"{seed}_original_"): v for key, v in data.items()
                if key.startswith(k)}, seed, "original")
    up = np.r_[data[k+"poses"][0, 6], data[k+"up"]]
    lost = np.flatnonzero(up < .8)
    limit = lost[0] if lost.size else len(up)
    walk = np.repeat(data[k+"control"][:, 3].astype(bool), 50)
    gait = np.r_[0, walk.cumsum()]
    ticks = np.flatnonzero(walk)
    sensor, gaps, ev, actual = [data[k+key] for key in ("sensor", "clearance", "requests", "vertical_gain")]
    assert np.isfinite(gaps).all() and (abs(gaps)<100).all()
    assert np.isfinite(ev).all() and (abs(ev[:, 6:])<=.10).all() and ev[:, 6:].any(axis=1).all()
    ground = sensor[:, :, 0]>0
    ok = confirmed(sensor, data[k+"weight"])
    expected = np.zeros_like(actual)
    rows = []
    for leg, name in enumerate(LEGS):
        events = ev[ev[:, 2]==leg]
        times = ticks[30 if leg in (1, 3, 5) else 80::100]
        times = times[~ground[times, leg]]
        trigger = (up[times]>0) & ((mode=="broad") | ((mode=="selective") & (up[times]<.95)))
        np.testing.assert_array_equal(events[:, 0], times[trigger])
        releases = {}
        for e in events:
            t, phase = e[:2].astype(int)
            assert gait[t]==phase
            end = min(len(up), np.searchsorted(gait, phase+56))
            age = gait[t:end]-phase
            curve = ramp(age)
            rel = np.flatnonzero(ok[t:end, leg] | (age>=50))
            if len(rel) and t+rel[0]<12000:
                r = rel[0]
                assert e[3]==t+r and e[4]==gait[t+r] and abs(e[5]-curve[r])<1e-9
                curve[r:] = curve[r]*ramp(5-(age[r:]-age[r]))
                releases[t] = (r, not ok[t+r, leg])
            else:
                assert e[3]==-1
            expected[t:end, leg] = curve
        for t, act in zip(times, trigger):
            contact = np.flatnonzero(ground[t:t+41, leg])
            support = np.flatnonzero(ok[t:t+41, leg])
            first = contact[0] if len(contact) else -1
            hold = support[0] if len(support) else -1
            r, timeout = releases.get(t, (-1, False))
            rows.append([seed, mode, name, t, act, t<limit and t+40<len(up),
                         limit if lost.size else -1, gaps[t, leg],
                         gaps[t+10, leg] if t+10<limit else np.nan,
                         first, hold, 0<=hold and t+hold<limit, r, timeout])
    np.testing.assert_allclose(actual, expected, atol=1e-10, rtol=0)
    np.testing.assert_allclose(np.diff(actual, axis=0)[~walk], 0, atol=1e-10)
    return rows


def analyze(data, seeds=SEEDS):
    rows = [r for s in seeds for m in MODES for r in measure(data, s, m)]
    a = pd.DataFrame(rows, columns=("seed mode leg ms acted eligible loss_ms gap gap10 "
                                    "touch_ms support_ms success release_ms timeout").split())
    keys = ["seed", "leg", "ms"]
    base = a[(a["mode"]=="original") & a.eligible]
    p = a[a.acted & a.eligible].merge(base[keys+["gap","gap10","touch_ms","success","support_ms"]],
                                      on=keys, suffixes=("", "_base"), validate="many_to_one")
    p["reduction"] = p.gap10_base-p.gap10
    p["shared"] = p.duplicated(keys, keep=False)
    stats = []
    for mode in MODES[1:]:
        for label in ["all", "shared", *LEGS]:
            h = p[p["mode"]==mode]
            if label=="shared":
                h = h[h.shared]
            elif label!="all":
                h = h[h.leg==label]
            stats.append([mode, label, len(h), h.seed.nunique(), h.reduction.count(), h.reduction.median(),
                          h.success.sum(), h.success_base.sum(), h.success.mean(), h.success_base.mean(),
                          (h.touch_ms.between(0, 10)).sum(), h.timeout.sum()])
    stats = pd.DataFrame(stats, columns=("mode group pairs histories observed median_mm supported original "
                                         "rate original_rate early timeouts").split())
    return dict(decisions=a, pairs=p, summary=stats)


def index_fall(data):
    seed = 657014
    stop = np.flatnonzero(data["657014_original_up"]<.8)[0]+1
    stable = [s for s in SEEDS if data[f"{s}_original_up"].min()>=.8]
    rows = []
    for mode in MODES:
        k = f"{seed}_{mode}_"
        ok = confirmed(data[k+"sensor"], data[k+"weight"])
        for leg in [1, 3]:
            for t in range(1570, stop):
                med = np.median([data[f"{s}_original_clearance"][t, leg] for s in stable])
                rows.append([mode, LEGS[leg], t, data[k+"clearance"][t, leg], med,
                             data[k+"vertical_gain"][t, leg], data[k+"sensor"][t, leg, 0]>0,
                             ok[t, leg], data[k+"up"][t-1]])
    return pd.DataFrame(rows, columns="mode leg ms gap stable_median gain contact support up".split())


def report(data):
    d, e, g = score(data, MODES)
    d["upright_pause"] = d.upright & d.pause
    for mode in MODES:
        mask = (g.panel=="A59") & (g.criterion=="pause") & (g["mode"]==mode)
        g.loc[mask, "observed"] = d.loc[d["mode"]==mode, "upright_pause"].sum()
    g["passed"] = g.observed >= g.required
    return dict(histories=d, epochs=e, gates=g, fall=index_fall(data), **analyze(data))


if __name__=="__main__":
    data = load()
    frames = report(data)
    for mode in MODES:
        np.savez_compressed(BASE+mode+".npz", **{k:v for k,v in data.items() if k.split("_")[1]==mode})
    for name, df in frames.items():
        df.to_csv(BASE+name+".csv", index=False)
    print(frames["summary"].round(4).to_string(index=False))
    g, d = frames["gates"], frames["histories"]
    print(g[g.panel=="A59"].pivot(index="criterion", columns="mode", values="observed").round(4))
    print(d.groupby("mode").speed.median(), d.groupby("mode").full.sum())
    print(d[~d.upright][["seed","mode","min_ms"]])
