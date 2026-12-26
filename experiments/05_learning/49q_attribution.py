"""49q. Matched 49l and 49n counts. Run from root in the brain environment."""
from importlib import import_module

import numpy as np
import pandas as pd

memory = import_module("49m_memory")


def report():
    counts, _, kc, targets = memory.replay.load_trials()
    test = counts[6:]
    a, deletion = test[:, 0], test[:, 1]
    post = np.stack([[np.load(f"results/exp49n_{name}_{sd}.npz")["post"]
                      for sd in memory.replay.SEEDS[6:]] for name in ("DM1", "DM4")])
    old = np.load("results/exp49j.npz")
    labels = pd.read_csv(
        "../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
        sep="\t", usecols=["root_id", "cell_type"],
    ).set_index("root_id").cell_type.reindex(old["roots"][targets]).to_numpy()
    d1, d4, _ = memory.memories(counts[:, 0], kc)
    oracle = np.isin(kc, old["selected"])
    pre, dest, syn = old["pre"], old["post"], abs(old["signed"])
    print("| Type | DM1 A | Loss 49n | Loss deletion | Extra loss deletion | DM4 A | Loss 49n | DM1 input 49n / deletion | DM4 input 49n |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for label in sorted(set(labels)) + ["All"]:
        ids = targets if label == "All" else targets[labels == label]
        m = np.isin(dest, ids)
        w = np.bincount(pre[m], weights=syn[m], minlength=a.shape[-1])[kc]
        drive = a[..., kc].sum(axis=0) * w

        def fraction(j, d):
            denom = drive[j].sum()
            return f"{(drive[j] @ d)/denom:.1%}" if denom else "—"

        base = a[..., ids].sum(axis=(0, 2))
        losses = base - np.array([post[j, :, j][:, ids].sum() for j in (0, 1)])
        prior = base[0] - deletion[:, 0][:, ids].sum()
        print(f"| {label} | {base[0]} | {losses[0]} | {prior} | {prior-losses[0]} | "
              f"{base[1]} | {losses[1]} | {fraction(0,d1)} / {fraction(0,oracle)} | "
              f"{fraction(1,d4)} |")
    print("Minimum losses", (3 * base + 9) // 10)
    for j in (0, 1):
        diff = post[1-j, :, j][:, targets].sum(axis=1)-post[j, :, j][:, targets].sum(axis=1)
        print(j, "opposite minus matched spikes", diff, "wins", (diff > 0).sum())


if __name__ == "__main__":
    report()
