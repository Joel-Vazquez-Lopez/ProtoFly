"""49zzc. The decision function sees only 30 MBON counts per observation."""
from importlib import import_module

import numpy as np
import pandas as pd

base = import_module("49zza_edges")


def score(mbon, beta):
    if mbon.shape != (30,) or beta.shape != (30,):
        raise ValueError("Expected 30 spike counts and 30 coefficients")
    return float(mbon @ beta)


class SpikeEdges(base.Edges):
    def __init__(self, brain, roots, ids):
        super().__init__(brain, roots, ids)
        lock = pd.read_csv("docs/49zzb-model.csv", float_precision="round_trip")
        np.testing.assert_array_equal(roots[self.targets], lock.root)
        self.beta = lock.beta.to_numpy()

    def sample(self, counts):
        mbon = counts[self.targets]
        decision = score(mbon, self.beta)
        perceived = int(counts[self.right].mean() > counts[self.left].mean())
        self.log.append([perceived, *mbon])
        return counts[self.kc], decision
