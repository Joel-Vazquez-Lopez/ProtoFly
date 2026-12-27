"""49zzg. Exact decomposition of changes in the margin favouring the target."""
import pandas as pd
import numpy as np


def main():
    model = pd.read_csv("docs/49zzb-model.csv", float_precision="round_trip")
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t", usecols=["root_id", "cell_type", "side"])
    cells = model.join(ann.set_index("root_id"), on="root", validate="1:1")
    assert set(cells.side) == {"left", "right"}
    ctrl = pd.read_csv("docs/49zzc-control.csv").set_index("episode")
    rows = []
    for tag in ("49zzc", "49zzf"):
        counts = pd.read_csv(f"docs/{tag}-counts.csv").set_index(["arm", "episode", "sample_order"])
        trials = pd.read_csv(f"docs/{tag}-results.csv")
        window = trials[trials.episode.between(2, 4) | (trials.episode >= 10+trials.initial)]
        raw, changes = [], []
        for r in window.itertuples():
            def difference(arm):
                x = counts.loc[[(arm, r.episode, i) for i in [1, 2]], cells.root.astype(str)].to_numpy(float)
                return (x[0]-x[1])*(1-2*(r.first ^ r.sugar))
            ref = ctrl.loc[r.episode]
            assert ref["first"] == r.first
            y = difference(r.arm)
            delta = y-difference("control")
            change = delta*cells.beta.to_numpy()
            expected = (r.first_score-r.second_score-ref.first_score+ref.second_score)*(1-2*(r.first ^ r.sugar))
            np.testing.assert_allclose(change.sum(), expected, rtol=0, atol=1e-7)
            changes.append(delta)
            raw.append(y)
            rows.append([tag, r.initial, r.episode, r.sugar, *change])
        x = np.asarray(raw)*cells.beta.to_numpy()
        shifts = np.asarray(changes)*cells.beta.to_numpy()
        cells[tag+"_counts"] = np.mean(changes, axis=0)
        cells[tag+"_shift"] = avg = shifts.mean(axis=0)
        gross = np.maximum(avg, 0)
        print(tag, "net", avg.sum(), "positive", gross.sum())
        for s in ("left", "right"):
            mask = cells.side.to_numpy() == s
            margin = x[:, mask].sum(axis=1)
            correct = (margin > 0).astype(int)
            by_target = np.bincount(window.sugar, weights=correct)
            print(s, "gross share", gross[mask].sum()/gross.sum(), "net", avg[mask].sum(),
                  "positive trials", (shifts[:, mask].sum(axis=1)>0).sum(), "wins", by_target,
                  "sufficient", correct.sum() >= 10 and by_target.min() >= 4)
        print(cells.nlargest(4, tag+"_shift").to_string(index=False))
    cells.to_csv("docs/49zzg-cells.csv", index=False)
    pd.DataFrame(rows, columns=["tag", "initial", "episode", "sugar", *cells.root.astype(str)]).to_csv(
        "docs/49zzg-contributions.csv", index=False)


if __name__ == "__main__":
    main()
