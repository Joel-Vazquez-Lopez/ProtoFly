"""49zzu. Align sample channels and average orientations before evaluation."""
import pandas as pd


def aligned(frame):
    assert set(frame.columns) == {"row", "layout", "first", "first_score", "second_score"}
    raw = (frame.first_score-frame.second_score)*(1-2*frame["first"])
    table = frame.assign(raw=raw).pivot(index="row", columns=["layout","first"], values="raw")
    assert table.shape[1] == 4 and table.notna().all().all()
    return pd.DataFrame({
        "order_left": (table[0,0]+table[0,1])/2,
        "order_right": (table[1,0]+table[1,1])/2,
        "layout_first": (table[0,0]+table[1,0])/2,
        "layout_second": (table[0,1]+table[1,1])/2,
        "all": table.mean(axis=1),
    })


def main():
    df = pd.read_csv("docs/49zzt-cross.csv", float_precision="round_trip")
    features = df["row layout first first_score second_score".split()]
    margins = aligned(features)
    data = pd.read_csv("docs/49zzq-errors.csv").loc[margins.index]
    assert data.sugar.eq(0).all()
    out = data[["history","episode","category"]].join(margins)
    failed = out.category == "reader"
    returns = failed & (out.episode == 6)
    assert returns.sum() == 2 and failed.sum() == 5 and len(out) == 10
    for name in ("order", "layout", "all"):
        scores = margins.filter(regex="^"+name)
        wins = (scores > 0).all(axis=1)
        out[name+"_ok"] = wins
        counts = [int(wins[k].sum()) for k in (failed, ~failed, returns)]
        print(name, "single orientations", (scores > 0).sum().tolist(), "errors, controls, returns", counts,
              "advance", counts[0] >= 4 and counts[1] >= 4 and counts[2] == 2)
    print(out.round(3).to_string())
    out.to_csv("docs/49zzu-symmetry.csv")


if __name__ == "__main__":
    main()
