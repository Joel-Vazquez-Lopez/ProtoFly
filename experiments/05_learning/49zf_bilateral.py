"""Exploratory paired summary of homologous descending types."""
from importlib import import_module

import numpy as np
import pandas as pd

v = import_module("49zc_validate")


def summaries(left, right):
    return {"common": (left+right)/2,
            "ipsi_minus_contra": (left-right)*np.array([[1], [-1]])}


def report():
    lock = pd.read_csv(v.s.LOCK)
    roots = np.load("results/exp49j.npz")["roots"]
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t", usecols=["root_id", "cell_type", "side", "super_class"])
    ann = ann.set_index("root_id").reindex(roots)
    rows = []
    for tag, seeds in [("49zc", v.SEEDS), ("49za", v.p.trials.TRANSFER_SEEDS)]:
        d = v.s.contrast(seeds, tag)
        for name in lock.loc[lock.descending, "name"]:
            group = (ann.cell_type == name) & (ann.super_class == "descending")
            ids = [np.flatnonzero(group & (ann.side == side)) for side in ("left", "right")]
            print(tag, name, [roots[i].tolist() for i in ids])
            if not all(map(len, ids)):
                continue
            left, right = [d[..., i].mean(-1) for i in ids]
            for metric, x in dict(left=left, right=right, **summaries(left, right)).items():
                means = x.mean(0)
                sign = np.sign(x.mean())
                hits = (sign*x.mean((1, 2)) > 0).sum()
                flag = (tag == "49zc" and metric not in ("left", "right") and hits == 10
                        and (sign*means >= 2).all())
                rows.append([tag, name, metric, *means.ravel(), hits, flag])
    return pd.DataFrame(rows, columns="tag type metric L1 L4 R1 R4 hits flag".split())


if __name__ == "__main__":
    table = report()
    print(table[table.tag == "49zc"].to_string(index=False))
    table.to_csv("docs/49zf-test.csv", index=False)
