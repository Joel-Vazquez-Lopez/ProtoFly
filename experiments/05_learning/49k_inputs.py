"""49k. Run after 49j_replay.py from the repository root with the brain environment."""
import numpy as np
import pandas as pd

data = np.load("results/exp49j.npz")
ann = pd.read_csv(
    "../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
    sep="\t", usecols=["root_id", "side", "cell_type", "cell_class", "super_class"],
).set_index("root_id").reindex(data["roots"])
eligible = ((ann.super_class == "sensory") & (ann.cell_class == "olfactory")
            & ann.side.isin(["left", "right"]))
outgoing = np.bincount(data["pre"], weights=abs(data["signed"]), minlength=len(ann))
sources = data["sources"]
counts = data["counts"]
assert ann.index.is_monotonic_increasing
for j, odour in enumerate(("DM1", "DM4")):
    pool = np.flatnonzero(eligible & (ann.cell_type == "ORN_" + odour))
    sample = pool[:38]
    assert len(sample) == 38
    fractions = []
    for side in ("left", "right"):
        mask = (ann.side == side).to_numpy()
        chosen = sample[mask[sample]]
        weight = outgoing[chosen].sum()
        ids = sources[mask[sources]]
        a, b = counts[:2, j][:, :, ids].sum(axis=2)
        fractions.append(1 - b.sum() / a.sum())
        print(odour, side, "pool", mask[pool].sum(), "selected", len(chosen),
              "weight", weight, "share", weight / outgoing[sample].sum(),
              "A", a, "B", b, "loss fraction", fractions[-1])
    print("Gap (percentage points)", 100 * abs(fractions[0] - fractions[1]))
