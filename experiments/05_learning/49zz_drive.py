"""49zz. Conditional efficacy on real edges at fixed spike counts."""
import argparse
from importlib import import_module

import numpy as np

rules = import_module("49zw_omissions")


def scale(w):
    return 1-.8*np.clip(10*w, 0, 1)


def prepare():
    policy = import_module("49z_policy")
    with np.load("results/exp49zy.npz") as data:
        ids = data["ids"]
    with np.load("results/exp49j.npz") as graph:
        roots = graph["roots"]
        _, _, kc, targets, (_, mask, *_) = policy.train()
        signed = graph["signed"][mask]
        pre = graph["pre"][mask]
        weight = np.bincount(pre, weights=np.maximum(signed, 0), minlength=len(roots))
        active = kc[weight[kc] > 0]
        np.testing.assert_array_equal(roots[active], ids)
        print("positive edges", (signed > 0).sum(), "inhibitory", (signed < 0).sum(), "KCs", len(active))
        np.save("results/exp49zz_weights.npy", weight[active])


def simulate():
    weight = np.load("results/exp49zz_weights.npy")
    with np.load("results/exp49zy.npz") as data:
        raw, centered = data["raw"], data["side"]
    drive = raw*weight
    for mode in ("total", "fraction"):
        def scores(k, layout, first, w):
            inputs = np.stack([drive[k][layout^o, o] for o in (first, 1-first)])
            changed = inputs @ scale(w)
            if mode == "total":
                return -changed
            base = inputs.sum(-1)
            assert base.min() > 0
            return 1-changed/base
        rules.simulate("49zz-"+mode, centered, scores)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "simulate", "report"])
    action = parser.parse_args().action
    if action == "prepare":
        prepare()
    elif action == "simulate":
        simulate()
    else:
        for mode in ("total", "fraction"):
            print(mode)
            rules.report("49zz-"+mode)
