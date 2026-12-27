"""49zzr. Independent repeated samples of the exact 49zzp trace."""
from pathlib import Path

import numpy as np
import pandas as pd


def select(df):
    scored = df[df.period != "excluded"]
    hits = scored[scored.correct & (scored.drive > 0)]
    chosen = []
    for r in scored[scored.category == "reader"].itertuples():
        chosen.append(r.Index)
        available = hits[(hits.history == r.history) & (hits.sugar == r.sugar)]
        if len(available):
            idx = (available.trial-r.trial).abs().idxmin()
            chosen.append(idx)
            hits = hits.drop(idx)
    return chosen


def simulate(block, edges, trial, cross=False):
    tag = "49zzt" if cross else "49zzr"
    df = pd.read_csv("docs/49zzq-errors.csv", float_precision="round_trip")
    for i in select(df)[block::2]:
        path = Path(f"results/exp{tag}_{i}.npz")
        if path.exists():
            continue
        row = df.loc[i]
        with np.load(f"results/exp49zzp_{row.history}.npz") as r:
            trace = r["traces"][row.trial]
            x = r["samples"][row.trial]
            d = r["diagnostics"].reshape(-1, 2, 31)[row.trial]
        seeds = [row.seed, 493001+2*i, 493002+2*i]
        if cross:
            seeds = [row.seed]*3
        draws = []
        for j, sd in enumerate(seeds):
            edges.trace = trace.copy()
            edges.log.clear()
            layout = int(row.layout) ^ int(cross and j in (1, 2))
            first = int(row["first"]) ^ int(cross and j in (0, 2))
            obs, diag, scores = trial(int(sd), layout, first, observe_only=True)
            np.testing.assert_array_equal(edges.trace, trace)
            if j == 0 and not cross:
                np.testing.assert_array_equal(obs, x)
                np.testing.assert_array_equal(diag, d)
                np.testing.assert_allclose(scores, [row.first_score, row.second_score], rtol=0, atol=1e-7)
            draws.append(diag)
            print(i, sd, scores, flush=True)
        np.savez_compressed(path, seeds=seeds, diagnostics=draws)


def report():
    df = pd.read_csv("docs/49zzq-errors.csv", float_precision="round_trip")
    cells = pd.read_csv("docs/49zzg-cells.csv", float_precision="round_trip")
    weights = cells.beta.where(cells.side == "right", 0).to_numpy()
    rows, counts = [], []
    for i in select(df):
        row = df.loc[i]
        with np.load(f"results/exp49zzr_{i}.npz") as data:
            np.testing.assert_array_equal(data["seeds"], [row.seed, 493001+2*i, 493002+2*i])
            d = data["diagnostics"]
        counts.append(d)
        scores = d[:, :, 1:] @ weights
        margins = (scores[:,0]-scores[:,1])*(1-2*(row["first"] ^ row.sugar))
        np.testing.assert_allclose(margins[0], row.spike, atol=1e-7, rtol=0)
        rows.append([i, row.history, row.arm, row.episode, row.category, *margins,
                     margins.mean(), (margins[1:] > 0).sum(), margins.mean() > 0])
    out = pd.DataFrame(rows, columns="row history arm episode category original fresh1 fresh2 mean fresh_hits averaged".split())
    out.to_csv("docs/49zzr-results.csv", index=False)
    np.savez_compressed("docs/49zzr-counts.npz", diagnostics=np.asarray(counts, dtype=np.int32))
    print(out.round(3).to_string(index=False))
    errors = out[out.category == "reader"]
    matches = out[out.category == "correct"]
    print("unmatched", len(errors)-len(matches), "unstable", (errors.fresh_hits > 0).sum(),
          "corrected", errors.averaged.sum(), "retained", matches.averaged.sum())
    print("advance", min(len(errors),len(matches)) >= 3 and (errors.fresh_hits > 0).mean() >= .5 and
          errors.averaged.mean() >= .5 and matches.averaged.mean() >= .9)


if __name__ == "__main__":
    report()
