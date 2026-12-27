"""49zza. Reweight existing KC outputs and read their relative efficacy."""
from importlib import import_module

import numpy as np

rules = import_module("49zw_omissions")
scale = import_module("49zz_drive").scale


class Edges:
    def __init__(self, brain, roots, ids):
        with np.load("results/exp49zy.npz") as calibration:
            self.kc = np.array([brain.index[r] for r in calibration["ids"]])
            self.center = calibration["center"]
        side = brain.ann.set_index("root_id").side.reindex(roots[ids]).to_numpy()
        self.left, self.right = ids[side == "left"], ids[side == "right"]
        self.edges = np.flatnonzero(brain.plastic)
        self.targets = brain.mb_pam
        self.syn = brain.synapses
        pre = np.array(self.syn.i[self.edges])
        positions = np.full(len(roots), -1)
        positions[self.kc] = np.arange(len(self.kc))
        self.index = positions[pre]
        self.base = np.array(self.syn.w_[self.edges])
        assert len(self.edges) == 15535 and self.index.min() >= 0 and self.base.min() > 0
        assert np.isin(self.syn.j[self.edges], self.targets).all()
        self.trace = np.zeros(len(self.kc))
        self.log = []

    def apply(self):
        factor = scale(self.trace*getattr(self, 'gain', 1))[self.index]
        assert factor.min() >= .2-1e-12 and factor.max() <= 1
        self.syn.w_[self.edges] = self.base*factor
        self.actual = np.array(self.syn.w_[self.edges])
        np.testing.assert_array_equal(self.actual, self.base*factor)

    def sample(self, counts):
        x = counts[self.kc]
        activity = x[self.index]
        baseline = activity @ self.base
        assert baseline > 0
        loss = 1-(activity @ self.actual)/baseline
        perceived = int(counts[self.right].mean() > counts[self.left].mean())
        self.log.append([perceived, counts[self.targets].sum(), baseline, loss,
                         (self.actual < self.base).sum(), (self.actual/self.base).min()])
        return x, loss

    def choose(self, obs, scores):
        idx = int(scores[1] > scores[0])
        centered = np.asarray(obs)-self.center[[int(r[0]) for r in self.log[-2:]]]
        return idx, rules.eligibility(centered, idx), np.asarray(scores)

    def contact(self, vector, spikes):
        self.trace = rules.update(self.trace, vector, spikes)
