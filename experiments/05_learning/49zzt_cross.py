"""49zzt. Score target-oriented choices for all four layout/order combinations."""
import numpy as np
import pandas as pd


def contrast(df, field):
    paired = df.groupby(["row", field]).margin.mean().unstack()
    return paired[0]-paired[1]


def report():
    original = pd.read_csv("docs/49zzq-errors.csv", float_precision="round_trip")
    repeat = pd.read_csv("docs/49zzr-results.csv")
    base = np.load("docs/49zzr-counts.npz")["diagnostics"][:,0]
    cells = pd.read_csv("docs/49zzg-cells.csv", float_precision="round_trip")
    beta = cells.beta.where(cells.side == "right", 0).to_numpy()
    rows, counts = [], []
    for j, i in enumerate(repeat.row):
        r = original.loc[i]
        with np.load(f"results/exp49zzt_{i}.npz") as data:
            np.testing.assert_array_equal(data["seeds"], [r.seed]*3)
            diag = np.concatenate([base[j:j+1], data["diagnostics"]])
        assert r.sugar == 0
        for k, condition in enumerate(("original", "order", "layout", "both")):
            layout = r.layout ^ (k//2)
            first = r["first"] ^ (k%2)
            scores = diag[k,:,1:] @ beta
            target = first ^ r.sugar
            margin = scores[target]-scores[1-target]
            if k == 0:
                np.testing.assert_allclose(margin, r.spike, atol=1e-7, rtol=0)
            rows.append([i, r.history, r.episode, r.category, r.seed, condition, layout, first,
                         layout ^ r.sugar, target, *scores, margin, margin > 0])
            counts.append(diag[k])
    df = pd.DataFrame(rows, columns=("row history episode category seed condition layout first "
                                     "target_side target_order first_score second_score margin correct").split())
    df.to_csv("docs/49zzt-cross.csv", index=False)
    np.savez_compressed("docs/49zzt-counts.npz", diagnostics=np.asarray(counts, dtype=np.int32))
    wins = df.groupby(["condition", "category"]).correct.sum().unstack()
    print(wins, "rescue", (wins >= 4).all(axis=1).to_dict())
    print(df.pivot(index="row", columns="condition", values="margin").round(3))
    for field in ("target_side", "target_order"):
        delta = contrast(df, field)
        consistent = max((delta > 0).sum(), (delta < 0).sum()) >= 8 and abs(delta.median()) >= .1
        print(field, "correct", df.groupby(field).correct.sum().to_dict(), "positive, negative",
              (delta > 0).sum(), (delta < 0).sum(), "median", delta.median(), "consistent", consistent)
    print("ties", (df.margin == 0).sum())


if __name__ == "__main__":
    report()
