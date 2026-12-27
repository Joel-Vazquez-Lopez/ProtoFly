"""49zy. Side-centred KC recognition and physical encounter learning."""
import argparse
from importlib import import_module

import numpy as np

rules = import_module("49zw_omissions")
NAMES = ("raw", "global", "side")


def compare(x, distractor=False):
    z = x/np.maximum(np.linalg.norm(x, axis=-1, keepdims=True), 1e-12)
    other = np.roll(z[::-1, :, ::-1], -1, axis=1)
    alternative = other[..., ::-1, :]
    if distractor:
        alternative = alternative[:, :, ::-1]
    return (z*(other-alternative)).sum(-1)


def prepare():
    import pandas as pd
    policy = import_module("49z_policy")
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t", usecols=["root_id", "super_class", "cell_class", "cell_type", "side"])
    roots = np.load("results/exp49j.npz")["roots"]
    a = ann.set_index("root_id").reindex(roots)
    ids, _ = import_module("49zu_pool").receptors(roots)
    left = ids[a.side.iloc[ids].to_numpy() == "left"]
    right = ids[a.side.iloc[ids].to_numpy() == "right"]
    _, _, kc, targets, (weights, *_) = policy.train()
    retained = kc[(weights > 0).any(1)]
    print("connected KCs", len(retained))

    def load(tag, seeds):
        c, _, _, cells, mb = policy.read("baseline", seeds, tag)
        np.testing.assert_array_equal(cells, kc)
        np.testing.assert_array_equal(mb, targets)
        pred = (c[..., right].mean(-1) > c[..., left].mean(-1)).astype(int)
        print(tag, "side correct", (pred == np.arange(2)[:, None]).sum(), "/", pred.size)
        return c[..., retained].astype(float), pred

    train, labels = load("49za", range(490101, 490107))
    center = np.stack([train[labels == j].mean(0) for j in (0, 1)])
    x, j = [np.stack(items) for items in zip(load("49zl_far", range(490601,490611)),
                                             load("49zq_far", range(490801,490811)))]
    views = [x, x-train.mean((0,1,2)), x-center[j]]
    records = []
    for name, view in zip(NAMES, views):
        margins = compare(view)
        wins = (margins > 0).sum((0,1))
        print(name, wins, wins.sum(), margins.mean(), "pass", wins.min() >= 16 and wins.sum() >= 72)
        extra = compare(view, distractor=True)
        correct = (extra > 0).sum((0,1))
        print("same-side distractor", correct, correct.sum(), extra.mean(),
              "pass", correct.min() >= 16 and correct.sum() >= 72)
        for key in np.ndindex(margins.shape):
            records.append([name, *key, margins[key], extra[key]])
    pd.DataFrame(records, columns="model bank start side odor margin distractor_margin".split()).to_csv(
        "docs/49zy-recognition.csv", index=False)
    np.savez_compressed("results/exp49zy.npz", **dict(zip(NAMES, views)), ids=roots[retained], center=center)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "simulate", "report"])
    action = parser.parse_args().action
    if action == "prepare":
        prepare()
    else:
        for name in NAMES:
            print(name, flush=True)
            tag = "49zy-"+name
            if action == "simulate":
                rules.simulate(tag, np.load("results/exp49zy.npz")[name])
            else:
                rules.report(tag)
