"""49zzc. The decision function sees only 30 MBON counts per observation."""
from importlib import import_module

import numpy as np
import pandas as pd

base = import_module("49zza_edges")


def score(mbon, beta):
    if mbon.shape != (30,) or beta.shape != (30,):
        raise ValueError("Expected 30 spike counts and 30 coefficients")
    return float(mbon @ beta)


def right_model(lock):
    cells = pd.read_csv("docs/49zzg-cells.csv")
    np.testing.assert_array_equal(cells.root, lock.root)
    assert set(cells.side) == {"left", "right"}
    return lock.assign(beta=lock.beta.where(cells.side == "right", 0.))


class SpikeEdges(base.Edges):
    def __init__(self, brain, roots, ids, right_only=False):
        super().__init__(brain, roots, ids)
        lock = pd.read_csv("docs/49zzb-model.csv", float_precision="round_trip")
        np.testing.assert_array_equal(roots[self.targets], lock.root)
        if right_only:
            lock = right_model(lock)
        self.beta = lock.beta.to_numpy()

    def sample(self, counts):
        mbon = counts[self.targets]
        decision = score(mbon, self.beta)
        perceived = int(counts[self.right].mean() > counts[self.left].mean())
        self.log.append([perceived, *mbon])
        return counts[self.kc], decision
