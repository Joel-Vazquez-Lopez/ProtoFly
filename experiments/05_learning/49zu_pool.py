"""49zu. Compare receptor identity pooling with the original KC memory."""
import argparse
from importlib import import_module

import numpy as np

test = import_module("49zt_encounters")


def receptors(brain_roots):
    import pandas as pd
    a = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                    sep="\t", usecols=["root_id", "super_class", "cell_class", "cell_type", "side"])
    a = a.set_index("root_id").reindex(brain_roots)
    ids = np.flatnonzero((a.super_class == "sensory") & (a.cell_class == "olfactory") &
                         a.cell_type.str.startswith("ORN_", na=False) & a.side.isin(["left", "right"]))
    groups, names = pd.factorize(a.cell_type.iloc[ids], sort=True)
    print("receptor cells, types", len(ids), len(names))
    return ids, groups


def diagnostic(features, tag):
    import pandas as pd
    df = pd.read_csv(f"docs/{tag}-trials.csv")
    x = np.sqrt(features.astype(float))
    x /= np.maximum(1, np.linalg.norm(x, axis=-1, keepdims=True))
    margins = []
    for r in df[(df.arm == "learn") & (df.trial < 12)].itertuples():
        t = r.trial-1
        side = r.layout ^ r.chosen
        query = x[t%2, (r.start+t)%10, side, r.chosen]
        next_obs = x[1-t%2, (r.start+t+1)%10]
        margins.append([query @ (next_obs[j, r.chosen]-next_obs[side, 1-r.chosen])
                        for j in (1-side, side)])
    a = np.array(margins)
    print(tag, "wins ties losses (opposite, same side)", (a>0).sum(0), (a==0).sum(0), (a<0).sum(0))


def prepare():
    ids, groups = receptors(np.load("results/exp49j.npz")["roots"])
    with np.load("results/exp49zt_inputs.npz") as data:
        diagnostic(data["features"], "49zt")
        features = []
        for cohort, start in [("49zl", 490601), ("49zq", 490801)]:
            series = []
            for sd in range(start, start+10):
                with np.load(f"results/exp{cohort}_far_baseline_{sd}.npz") as r:
                    series.append(np.apply_along_axis(lambda c: np.bincount(groups, weights=c[ids]), -1, r["counts"]))
            features.append(series)
        np.savez_compressed("results/exp49zu_inputs.npz", features=features, taste=data["taste"], sensory=data["sensory"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "simulate", "report"])
    action = parser.parse_args().action
    if action == "prepare":
        prepare()
    elif action == "simulate":
        test.simulate("49zu")
    else:
        test.report("49zu")
        diagnostic(np.load("results/exp49zu_inputs.npz")["features"], "49zu")
