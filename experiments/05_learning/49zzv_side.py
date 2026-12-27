"""49zzv. Learn a nuisance offset only on historical no-update samples."""
import numpy as np
import pandas as pd


def fit(scores, side):
    return np.array([scores[side == i].mean() for i in (0,1)])


def rms(scores):
    return np.sqrt(np.mean((scores[...,0]-scores[...,1])**2))


def calibrate(beta):
    bank = []
    for name in ("49zzc", "49zzh", "49zzl"):
        parts = []
        for b in (0, 1):
            with np.load(f"results/exp{name}_control_{b}.npz") as r:
                parts.append(r["diagnostics"].reshape(6,2,31))
        bank.append(np.stack(parts,axis=1).reshape(12,2,31))
    bank = np.stack(bank)
    side = bank[:,:,:,0].astype(int)
    scores = bank[:,:,:,1:] @ beta
    assert np.isin(side,[0,1]).all()
    held = np.empty_like(scores)
    ok = True
    for i in range(3):
        m = np.arange(3) != i
        offset = fit(scores[m], side[m])
        held[i] = scores[i]-offset[side[i]]
        print(i, "RMS", rms(scores[i]), rms(held[i]))
        ok &= rms(held[i]) <= 1.1*rms(scores[i])
    offset = fit(scores,side)
    ok &= rms(held) < rms(scores)
    print("pooled", rms(scores), rms(held), "means", offset, "pass", ok)
    np.savez_compressed("docs/49zzv-calibration.npz", scores=scores, side=side, offset=offset, held=held)
    return offset, ok


def evaluate(df, raw, side, offset):
    oriented = 1-2*(df["first"] ^ df.sugar)
    new = raw-offset[side]
    df["before"] = (raw[:,0]-raw[:,1])*oriented
    df["after"] = (new[:,0]-new[:,1])*oriented
    df["hit"] = df.after > 0
    df["changed"] = (df.before > 0) != df.hit
    return df


def main():
    cells = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = cells.beta.where(cells.side == "right",0).to_numpy()
    offset, ok = calibrate(beta)
    df = pd.read_csv("docs/49zzq-errors.csv",float_precision="round_trip")
    with np.load("docs/49zzp-replay.npz") as data:
        raw = data["mbon"] @ beta
        df = evaluate(df,raw,data["side"],offset)
    np.testing.assert_allclose(df.before,df.spike,atol=1e-8,rtol=0)
    df.to_csv("docs/49zzv-results.csv",index=False)
    scored = df[df.period != "excluded"]
    print(df[df.changed]["history arm episode sugar before after".split()].round(3).to_string(index=False))
    result = scored.groupby("sugar").hit.agg(["sum","size"])
    print("scored", scored.hit.sum(), result.to_string())
    ok &= scored.hit.sum() >= 40 and (result["sum"] >= result["size"].clip(upper=19)).all()
    late = df[df.offset>=2].groupby(["history","offset"]).hit.all()
    print("late",late.groupby(level=0).sum().tolist(), "acq", df[df.episode.between(2,4)].hit.sum(),
          "pre-switch last",df[df.offset==-1].hit.sum(), "before",df[df.period=="before"].hit.sum(),
          "returns", df[df.episode==6].hit.sum())
    ok &= late.sum() >= 7 and late.groupby(level=0).any().all() and df[df.episode==6].hit.all()
    probe = pd.read_csv("docs/49zzt-cross.csv",float_precision="round_trip")
    probe["sugar"] = df.sugar.to_numpy()[probe.row]
    d = np.load("docs/49zzt-counts.npz")["diagnostics"]
    probe = evaluate(probe, d[:,:,1:] @ beta, d[:,:,0].astype(int), offset)
    np.testing.assert_allclose(probe.before,probe.margin,atol=1e-8,rtol=0)
    probe.to_csv("docs/49zzv-cross.csv",index=False)
    controls = probe[probe.category=="correct"]
    print("probes",probe.hit.sum(), "matched successes",controls.hit.sum())
    print("advance",ok and probe.hit.sum() >= 36 and controls.hit.all())


if __name__ == "__main__":
    main()
