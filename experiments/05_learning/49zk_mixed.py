"""49zk. Supervised mixed-intensity engineering control."""
from importlib import import_module

import numpy as np
import pandas as pd

val = import_module("49zh_validate")
h = val.h
SEEDS = tuple(range(490401, 490411))
LOCK = "docs/49zk-weights.csv"


def fit():
    base = pd.read_csv(h.LOCK)
    with np.load("results/exp49j.npz") as r:
        ids = np.r_[base.loc[base.model == "direct", "index"].to_numpy(), r["sources"]]
        roots = r["roots"][ids]
    assert len(set(ids)) == 34
    sets = [(h.p.SEEDS[6:], "49z"), (h.v.SEEDS, "49zc"), (h.p.trials.TRANSFER_SEEDS, "49za")]
    a, b = [np.concatenate([h.p.read(case, seeds, tag)[0][..., ids] for seeds, tag in sets])
            for case in h.v.CASES[1:]]
    x = np.stack((a, b))
    assignment, _, _, odor = np.indices(x.shape[:-1])
    center, weight = h.ridge(x.reshape(-1, len(ids)), np.where(assignment == odor, 1, -1).ravel())
    model = pd.DataFrame(dict(model="mixed", index=ids, root=roots, center=center, beta=weight))
    pd.concat([base[base.model == "side"], model]).to_csv(LOCK, index=False)


def validate():
    idx = pd.read_csv(h.v.s.LOCK)["index"].to_numpy()
    print("full intensity regression")
    c, _, _ = h.v.records("49zh", h.SEEDS, idx)
    val.evaluate(c, h.SEEDS, "49zh", LOCK, "49zk-full", ("mixed",), export=False)
    print("independent half intensity")
    c, targets, _ = h.v.records("49zk", SEEDS, idx)
    try:
        h.v.memory(c, targets)
    except AssertionError:
        print("Memory gate failed. No body export.")
        val.evaluate(c, SEEDS, "49zk", LOCK, "49zk", ("mixed",), export=False)
        return
    val.evaluate(c, SEEDS, "49zk", LOCK, "49zk", ("mixed",))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate", action="store_true")
    if parser.parse_args().validate:
        validate()
    else:
        fit()
