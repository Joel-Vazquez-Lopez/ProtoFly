"""49zzc. Reconstruct spike-only choices and compare paired physical controls."""
import argparse
from importlib import import_module

import numpy as np
import pandas as pd

audit_path = import_module("49zv_report").audit_path
lock = import_module("49zzb_spikes").LOCK


def audit(tag, block, model):
    control = tag.endswith("control")
    seed0 = {"49zzh": 492301, "49zzl": 492401, "49zzo": 492401}.get(tag.split("_")[0], 492201)
    with np.load(f"results/exp{tag}_{block}.npz") as r:
        df = pd.DataFrame(r["records"], columns=("initial episode seed layout first sugar chosen contact mn9 ms "
                                                 "up first_score second_score").split())
        path = pd.DataFrame(r["trajectories"], columns=("initial episode ms near1 right1 near4 right4 diff1 diff4 "
                                                        "direction count walking x y yaw up d1 d4").split())
        samples = r["samples"]
        diag = r["diagnostics"].reshape(len(df), 2, 31)
    for col in df.columns[:10]:
        df[col] = df[col].astype(int)
    assert len(df) == (6 if control else 12)
    values = diag[:, :, 1:]
    scores = values @ model.beta.to_numpy()
    np.testing.assert_allclose(scores, df[["first_score", "second_score"]], rtol=0, atol=1e-7)
    for i, row in enumerate(df.itertuples()):
        t = i*2+block if control else i
        assert row.episode == t+1 and row.seed == seed0+t and row.layout == t%2 and row.first == (t//2)%2
        if not control:
            assert row.sugar == (block if tag.startswith("49zzo") else block ^ int(t >= 7+block))
            assert (row.mn9 < 0) == (row.contact < 0)
        else:
            assert row.mn9 == -1
        assert row.chosen == row.first ^ int(scores[i,1] > scores[i,0])
        audit_path(path, row)
    totals = values.sum(-1)
    kc = samples.sum(-1)
    df["total_choice"] = df["first"] ^ totals.argmin(1)
    df["ratio_choice"] = df["first"] ^ (totals/np.maximum(kc, 1)).argmin(1)
    label = "control" if control else f"learn{block}"
    path["arm"] = label
    df["arm"] = label
    if control:
        for frame in (df, path):
            frame["initial"] = -1
        df["sugar"] = -1
    counts = pd.DataFrame(values.reshape(-1,30).astype(int), columns=model.root.astype(str).to_list())
    counts.insert(0, "kc", kc.ravel().astype(int))
    counts.insert(0, "sample_order", np.tile([1,2], len(df)))
    counts.insert(0, "episode", np.repeat(df.episode.to_numpy(),2))
    counts.insert(0, "arm", label)
    return df, path, counts, samples[0], values[0]


def report(name="49zzc"):
    model = pd.read_csv(lock, float_precision="round_trip")
    if name == "49zzl":
        model = import_module("49zzc_reader").right_model(model)
    ctrl = name+"_control" if name in ("49zzh", "49zzl") else "49zzc_control"
    pieces = [audit(tag, block, model) for tag in (name, ctrl) for block in (0,1)]
    for j in (3,4):
        for other in (1,2):
            np.testing.assert_array_equal(pieces[0][j], pieces[other][j])
    for j, section in [(1,"traces"),(2,"counts")]:
        pd.concat([p[j] for p in pieces], ignore_index=True).to_csv(f"docs/{name}-{section}.csv", index=False)
    df = pd.concat([p[0] for p in pieces[:2]], ignore_index=True)
    control = pd.concat([p[0] for p in pieces[2:]]).sort_values("episode")
    assert control.episode.tolist() == list(range(1,13))
    if name != "49zzf":
        control.to_csv(f"docs/{name}-control.csv", index=False)
    df["control_contact"] = df.episode.map(control.set_index("episode").contact)
    df["correct"] = df.contact == df.sugar
    df["delivered"] = df.correct & (df.episode != 5)
    df["taste_ok"] = (df.contact >= 0) & ((df.mn9 >= 30) == df.delivered)
    df["control_correct"] = df.control_contact == df.sugar
    df.to_csv(f"docs/{name}-results.csv", index=False)
    print(df[["initial","episode","sugar","contact","mn9","correct","control_contact","total_choice","ratio_choice"]].to_string(index=False))
    offset = df.episode-8-df.initial
    early = df.episode.between(2, 4)
    late = offset >= 2
    omission = df.episode.between(5, 6)
    window = df[early | late]
    advantage = window.correct.mean()-window.control_correct.mean()
    recovered = df[offset.between(0,2)].groupby("initial").correct.any()
    upright = min(df.up.min(), control.up.min())
    print("taste", df.taste_ok.sum(), "early", df[early].correct.sum(), "omission and return",
          df[omission].correct.sum(), "recovered", recovered.tolist(), "late", df[late].correct.sum(),
          "min up", upright, "combined live/control", window.correct.sum(), window.control_correct.sum())
    print("all 24 intended choices", {k:int((df[k] == df.sugar).sum()) for k in
          ["chosen","total_choice","ratio_choice","contact","control_contact"]})
    gain_ok = name not in ("49zzh", "49zzl") or window.correct.sum() >= 10
    if name == "49zzl":
        measured = df[df.contact >= 0]
        for cutoff in (17, 30):
            hit = measured.mn9 >= cutoff
            print("threshold", cutoff, "FP", (hit & ~measured.delivered).sum(),
                  "FN", (~hit & measured.delivered).sum())
        print("discriminating responses", measured.mn9.between(17, 29).sum())
    if name == "49zzf":
        for i in [0, 1]:
            with np.load(f"results/exp49zzc_{i}.npz") as a, np.load(f"results/exp49zzf_{i}.npz") as b:
                for key in ["records", "samples", "trajectories", "diagnostics"]:
                    n = {"trajectories": int(a["records"][0,9]/50), "diagnostics": 2}.get(key, 1)
                    np.testing.assert_array_equal(a[key][:n], b[key][:n])
        old = pd.read_csv("docs/49zzc-results.csv")
        np.testing.assert_array_equal(old[["initial","episode","seed","sugar"]], df[["initial","episode","seed","sugar"]])
        improvement = window.correct.sum()-old.loc[early | late, "correct"].sum()
        print("extra intended contacts", improvement)
        gain_ok = improvement >= 2
    print("pass", gain_ok and df.taste_ok.sum() >= 22 and df[early].correct.sum() >= 5 and
          df[omission].correct.all() and df[late].correct.sum() >= 4 and recovered.all() and
          upright >= .8 and advantage >= .25)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--strong", action="store_true")
    parser.add_argument("--fresh", action="store_true")
    parser.add_argument("--right-only", action="store_true")
    args = parser.parse_args()
    report("49zzl" if args.right_only else "49zzh" if args.fresh else "49zzf" if args.strong else "49zzc")
