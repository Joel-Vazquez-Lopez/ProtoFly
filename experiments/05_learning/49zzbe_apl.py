"""49zzbe. Replay fixed incoming events through the first threshold crossing."""
import numpy as np
import pandas as pd


def events(data):
    roots, apl = data["root"], data["apl"]
    impulses = np.zeros((2, len(roots), 9000))
    times = {}
    for root, t in zip(data["spikes"], data["arrivals"]):
        times.setdefault(root, []).append(t)
    seen = set()
    for pre, i, w in zip(data["source"], np.searchsorted(roots, data["target"]), data["w"]):
        drop = int(pre == apl[i])
        if drop:
            assert w < 0
            seen.add(i)
        if pre in times:
            np.add.at(impulses[drop, i], times[pre], w)
    assert len(seen) == len(roots)
    return impulses


def replay(x, y, keep, removed, v, g):
    a, b = np.exp(-.1/20), np.exp(-.1/5)
    c = (a-b)/3
    err = np.zeros_like(x)
    first = np.full(len(x), -1)
    u, z = x.copy(), y.copy()
    for t, (k, r) in enumerate(zip(keep.T, removed.T)):
        drive = y+k+r
        x, y = a*x+c*drive, b*drive
        err = np.maximum(err, np.maximum(abs(x-52-v[:, t]), abs(y-g[:, t])))
        live = first < 0
        z[live] += k[live]
        u[live] = a*u[live]+c*z[live]
        z[live] *= b
        first[live & (u > 7)] = t
    return err, first


def screen(d):
    assert len(d) == 163*16 and d.initial.eq(d.history%2).all()
    pairs = d.pivot(index=["source","side","history","initial"], columns="sugar",
                    values=["eligible","first_step"])
    assert not pairs.isna().any().any()
    ok = pairs.eligible.all(axis=1)
    e, s = (pairs.first_step[i].ge(0) for i in [0,1])
    votes = pd.DataFrame(dict(sugar_only=ok&s&~e, empty_only=ok&e&~s,
                              both=ok&s&e, neither=ok&~e&~s, excluded=~ok))
    out = votes.groupby(level=["source","side"]).sum()
    assert out.sum(axis=1).eq(8).all()
    for name in ["sugar","empty"]:
        split = votes[name+"_only"].groupby(level=["source","side","initial"]).sum().unstack()
        for i in [0,1]:
            out[name+str(i)] = split[i]
        out[name+"_pass"] = ((out[name+"_only"] >= 7) & (split.min(axis=1) >= 3)
                             & (out.both == 0) & (out.excluded == 0)
                             & (out["empty_only" if name=="sugar" else "sugar_only"] == 0))
    return out.reset_index()


def main():
    trials = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    selected = pd.read_csv("docs/49zzbd-inputs.csv").query("dominant and label=='APL'").sort_values("source")
    earlier = pd.read_csv("docs/49zzbc-inputs.csv").set_index(["history","source"])
    frames, sparse = [], []
    for row in trials.itertuples():
        h = row.history
        with np.load(f"results/exp49zzbe_{h}_{row.arm}.npz") as data:
            roots = data["root"]
            np.testing.assert_array_equal(roots, selected.source)
            np.testing.assert_array_equal(data["apl"], selected.input_root)
            keep, removed = events(data)
            v, g, ready = data["v"], data["g"], data["ready"].all(axis=1)
        silent = earlier.loc[h].loc[roots, "sugar_spikes" if row.delivered else "empty_spikes"].to_numpy()==0
        err, first = replay(v[:,0]+52,g[:,0],keep,removed,v[:,1:],g[:,1:])
        valid = silent & ready & (err<=1e-6) & (v.max(axis=1)<=-45)
        i, t = np.nonzero(keep)
        sparse.append((i+len(frames)*len(roots),t,keep[i,t]))
        frames.append(pd.DataFrame(dict(source=roots,side=selected.side.to_numpy(),history=h,
            initial=row.initial,sugar=int(row.delivered),arm=row.arm,v0=v[:,0],g0=g[:,0],
            silent=silent,ready=ready,error=err,eligible=valid,first_step=np.where(valid,first,-1))))
    d = pd.concat(frames,ignore_index=True)
    out = screen(d)
    d.to_csv("docs/49zzbe-windows.csv",index=False)
    out.to_csv("docs/49zzbe-summary.csv",index=False)
    i,t,k = map(np.concatenate, zip(*sparse))
    np.savez_compressed("docs/49zzbe-events.npz",row=i.astype("int16"),step=t.astype("int16"),kick=k)
    print(d.groupby(["side","sugar"]).agg({"eligible":"sum","error":"max","silent":"sum","ready":"sum"}))
    print(out.groupby("side").sum(numeric_only=True).drop(columns="source").to_string())
    links = pd.read_csv("docs/49zzbc-links.csv").query("category=='opposed'")
    for name in ["sugar","empty"]:
        passed = out.loc[out[name+"_pass"],"source"]
        print(name, "targets",links.loc[links.source.isin(passed),"root"].nunique(),
              "best",out.groupby("side")[name+"_only"].max().to_dict())


if __name__ == "__main__":
    main()
