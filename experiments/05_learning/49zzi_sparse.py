"""49zzi. Offline reduced readers on matched 49zzh observations."""
import numpy as np
import pandas as pd

TRIO = (720575940628783363, 720575940623381956, 720575940617552340)


def main():
    cells = pd.read_csv("docs/49zzg-cells.csv", float_precision="round_trip")
    mask = cells.root.isin(TRIO).to_numpy()
    assert mask.sum() == 3 and cells.side[mask].eq("right").all()
    beta = cells.beta.to_numpy()
    weights = {"trio": beta*mask, "sum": -mask.astype(float),
               "right": beta*(cells.side == "right").to_numpy(), "full": beta}
    counts = pd.read_csv("docs/49zzh-counts.csv").sort_values(["arm", "episode", "sample_order"])
    tensors = counts[cells.root.astype(str)].to_numpy().reshape(3, 12, 2, 30)
    df = pd.read_csv("docs/49zzh-results.csv")
    control = pd.read_csv("docs/49zzh-control.csv")
    np.testing.assert_array_equal(df["first"], np.tile(control["first"], 2))
    sign = 1-2*(df["first"] ^ df.sugar)
    window = df.episode.between(2, 4) | (df.episode >= 10+df.initial)
    omission = df.episode.between(5, 6)
    output = df["initial episode layout sugar chosen".split()].copy()
    for name, coeff in weights.items():
        margin = (tensors[:, :, 0]-tensors[:, :, 1]) @ coeff
        observed = margin[1:].ravel()
        if name == "full":
            np.testing.assert_allclose(observed, df.first_score-df.second_score, atol=1e-7, rtol=0)
        output[name] = observed*sign
        output[name+"_control"] = np.tile(margin[0], 2)*sign
        ok = output[name] > 0
        baseline = output[name+"_control"] > 0
        wins = ok[window].sum()
        reference = baseline[window].sum()
        by_odor = ok[window].groupby(df.sugar).sum()
        by_layout = ok[window].groupby(df.layout).sum()
        same = ((observed*(1-2*(df["first"] ^ df.chosen)) > 0) & (df.episode > 1)).sum()
        passed = (wins >= 10 and by_odor.min() >= 4 and ok[omission].all()
                  and same >= 18 and wins-reference >= .25*window.sum())
        print(name, "window/control", wins, reference, "target", by_odor.tolist(), "layout", by_layout.tolist(),
              "omission", ok[omission].sum(), "agreement", same, "ties", (observed == 0).sum(), "pass", passed)
    output.to_csv("docs/49zzi-sparse.csv", index=False)


if __name__ == "__main__":
    main()
