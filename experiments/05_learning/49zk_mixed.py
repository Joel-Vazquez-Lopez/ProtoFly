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


if __name__ == "__main__":
    fit()
