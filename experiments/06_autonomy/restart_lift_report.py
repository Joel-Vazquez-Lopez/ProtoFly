"""Reconstruct A66 interventions, decompose foot clearance and score the panel."""
import numpy as np
import pandas as pd
from scipy.spatial.transform import Rotation
from restart_lift import BASE, MODES, SEEDS, LEGS, path
from support_report import confirmed, measure as horizontal
from stance_report import audit as score

INDEX = 657014
TARGET = [1, 3]


def load(seeds=SEEDS):
    data = {}
    for mode in MODES:
        for seed in seeds:
            with np.load(path(seed, mode)) as f:
                data.update({f"{seed}_{mode}_{k}": v for k, v in f.items()})
    return data


def verify(data, seed, mode):
    k = f"{seed}_{mode}_"
    horizontal({key.replace(k, f"{seed}_original_"): v for key, v in data.items()
                if key.startswith(k)}, seed, "original")
    c = data[k+"control"]
    w = c[:, 3].astype(bool)
    starts = np.flatnonzero(w & ~np.r_[False, w[:-1]])[1:]
    points = data[k+"checkpoints"]
    t = np.repeat(starts*50, 50)+np.tile(np.arange(1, 51), len(starts))
    np.testing.assert_array_equal(points[:, 0], t)
    frozen, raw, half, actual = np.split(points[:, 1:], 4, axis=1)
    np.testing.assert_allclose(frozen, np.repeat(frozen[::50], 50, axis=0))
    walking = np.cumsum(np.repeat(w, 50))
    phase = (walking[t-1, None]/100+data[k+"phase"]/(2*np.pi))%1
    expected = .5*data[k+"lift"]*np.sin(np.pi*np.maximum(0, phase-.6)/.4)
    np.testing.assert_allclose(half, expected, atol=1e-8, rtol=0)
    u = np.minimum(((t-1)%50+1)/30, 1.)[:, None]
    ease = frozen+(raw-frozen)*u*u*(3-2*u)
    np.testing.assert_allclose(actual, {"original":raw, "half":raw-half, "ease":ease}[mode],
                               atol=1e-10, rtol=0)
    keep = (t>=1250) & (t<=1650)
    np.testing.assert_allclose(actual[keep], data[k+"commands"][t[keep]-1250])
    sensor, gaps = data[k+"sensor"], data[k+"clearance"]
    assert np.all(gaps[sensor[:, :, 1]>0] <= .00100001)
    assert np.all(gaps[sensor[:, :, 1]==0] >= .00099999)
    return starts*50


def breakdown(height, axis, local, gap, ref):
    """Exact endpoint split of height + vertical axis dot leg vector + surface offset."""
    translation = height-height[ref]
    rotation = ((axis-axis[ref])*(local+local[ref])).sum(axis=1)/2
    motion = ((axis+axis[ref])*(local-local[ref])).sum(axis=1)/2
    offset = gap-height-(axis*local).sum(axis=1)
    surface = offset-offset[ref]
    np.testing.assert_allclose(translation+rotation+motion+surface, gap-gap[ref], atol=1e-7, rtol=0)
    return translation, rotation, motion, surface


def trace_rows(data, seed, mode):
    k = f"{seed}_{mode}_"
    kin = data[k+"kin"]
    t = kin[:, 0].astype(int)
    np.testing.assert_array_equal(t, np.arange(1250, 1651))
    R = Rotation.from_quat(kin[:, [5, 6, 7, 4]]).as_matrix()
    np.testing.assert_allclose(R[:, 2, 2], data[k+"up"][t-1], atol=1e-9, rtol=0)
    tips = kin[:, 8:].reshape(len(t), 6, 3)
    sensor = data[k+"sensor"]
    ok = confirmed(sensor, data[k+"weight"])
    rows = []
    for leg in TARGET:
        local = np.einsum("nji,nj->ni", R, tips[:, leg]-kin[:, 1:4])
        gap = data[k+"clearance"][t, leg]
        terms = breakdown(kin[:, 3], R[:, 2], local, gap, 300)
        frame = pd.DataFrame(dict(seed=seed, mode=mode, leg=LEGS[leg], ms=t, up=R[:, 2, 2],
                                  height=kin[:, 3], gap=gap, tip_z=tips[:, leg, 2], local_z=local[:, 2],
                                  translation=terms[0], rotation=terms[1], articulation=terms[2],
                                  surface=terms[3], contact=sensor[t, leg, 0]>0, support=ok[t, leg],
                                  adhesion=sensor[t, leg, 3], force=sensor[t, leg, 2]))
        rows.append(frame)
    return pd.concat(rows, ignore_index=True)


def first(mask, t):
    return int(t[mask][0]) if mask.any() else -1


def diagnostic(data):
    traces, joints, restarts, timings = [], [], [], []
    for seed in SEEDS:
        for mode in MODES:
            starts = verify(data, seed, mode)
            k = f"{seed}_{mode}_"
            up = np.r_[data[k+"poses"][0, 6], data[k+"up"]]
            gaps = data[k+"clearance"]
            ok = confirmed(data[k+"sensor"], data[k+"weight"])
            for start in starts:
                for leg in TARGET:
                    restarts.append([seed, mode, start, LEGS[leg], up[start], up[start:start+51].min(),
                                     gaps[start, leg], gaps[start+30, leg], gaps[start:start+51, leg].max(),
                                     ok[start+1:start+51, leg].any()])
            if seed!=INDEX and mode!="original":
                continue
            f = trace_rows(data, seed, mode)
            traces.append(f)
            if seed!=INDEX:
                continue
            assert 1550 in starts
            for name, g in f.groupby("leg"):
                h = g[g.ms.between(1551, 1613)]
                t = h.ms.to_numpy()
                z = g.loc[g.ms==1550,"height"].iloc[0]
                timings.append([mode, name, first(h.gap.to_numpy()>.1, t), first(h.up.to_numpy()<.95, t),
                                first(h.height.to_numpy()>z+.1, t), first(h.support.to_numpy(), t),
                                first(up<.8, np.arange(len(up)))])
                for i, joint in enumerate(data[k+"order"]):
                    if not joint.split("-")[1].startswith(name+"_"):
                        continue
                    for field in ("commands", "actual"):
                        x = data[k+field][:, i]
                        for end in (1560, 1565, 1580, 1613):
                            v = x[300:end-1249]-x[300]
                            j = np.argmax(abs(v))
                            joints.append([mode, name, joint, field, end, v[-1], v[j], 1550+j])
    trace = pd.concat(traces, ignore_index=True)
    ref = trace[trace.seed!=INDEX].groupby(["leg","ms"])[["gap","height","up"]].median().add_prefix("stable_")
    idx = trace[trace.seed==INDEX].join(ref, on=["leg","ms"]).reset_index(drop=True)
    return dict(trace=idx,
                restarts=pd.DataFrame(restarts, columns="seed mode start leg up min_up gap gap30 peak supported".split()),
                joints=pd.DataFrame(joints, columns="mode leg joint field end delta peak_delta peak_ms".split()),
                timing=pd.DataFrame(timings, columns="mode leg gap_ms tilt_ms rise_ms support_ms loss_ms".split()))


def report(data):
    d, e, g = score(data, MODES)
    d["upright_pause"] = d.upright & d.pause
    for mode in MODES:
        mask = (g.panel=="A59") & (g.criterion=="pause") & (g["mode"]==mode)
        g.loc[mask, "observed"] = d.loc[d["mode"]==mode, "upright_pause"].sum()
    g["passed"] = g.observed >= g.required
    return dict(histories=d, epochs=e, gates=g, **diagnostic(data))


if __name__=="__main__":
    data = load()
    frames = report(data)
    for mode in MODES:
        np.savez_compressed(BASE+mode+".npz", **{k:v for k,v in data.items() if k.split("_")[1]==mode})
    for name, df in frames.items():
        df.to_csv(BASE+name+".csv", index=False)
    print(frames["timing"].to_string(index=False))
    g, d = frames["gates"], frames["histories"]
    print(g[g.panel=="A59"].pivot(index="criterion", columns="mode", values="observed").round(4))
    print(d.groupby("mode").speed.median(), d.groupby("mode").full.sum())
    print(d[~d.upright][["seed","mode","min_ms"]])
