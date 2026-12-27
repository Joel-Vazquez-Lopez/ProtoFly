"""49z. Local conditional rule and count comparator, without test odour or side labels."""
from importlib import import_module
from itertools import combinations

import numpy as np

trials = import_module("49z_trials")
SEEDS, RESULTS = trials.SEEDS, trials.RESULTS
TOL = 1e-12  # Numerical ties in normalised coordinates do not qualify.


def read(case, seeds, tag="49z"):
    rows = []
    for sd in seeds:
        with np.load(RESULTS / f"exp{tag}_{case}_{sd}.npz") as r:
            assert r["seed"] == sd
            ids = [r[k] for k in ("kc", "targets", "motor")]
            if rows:
                for a, b in zip(ref, ids):
                    np.testing.assert_array_equal(a, b)
            else:
                ref = ids
            rows.append([r[k] for k in ("counts", "prefix", "windows")])
    counts, prefix, windows = [np.stack(arr) for arr in zip(*rows)]
    kc, targets, motor = ref
    np.testing.assert_array_equal(windows.sum(axis=-1), counts[..., motor])
    assert (counts[..., kc] >= prefix).all()
    return counts, prefix, windows, kc, targets


def connectivity(kc, targets):
    with np.load(RESULTS / "exp49j.npz") as old:
        np.testing.assert_array_equal(targets, old["sources"])
        n = len(old["roots"])
        col = np.full(n, -1)
        row = np.full(n, -1)
        col[targets] = np.arange(len(targets))
        row[kc] = np.arange(len(kc))
        i, j = row[old["pre"]], col[old["post"]]
        mask = (i >= 0) & (j >= 0)
        weights = np.zeros((len(kc), len(targets)))
        np.add.at(weights, (i[mask], j[mask]), np.abs(old["signed"][mask]))
        return weights, mask, i[mask], j[mask]


def labels(which):
    """Reward bits in seed, side, odour order. Every pair contains exactly one reward."""
    bits = np.zeros((12, 2), dtype=bool)
    bits[:, 1] = True
    bits[list(which)] = [True, False]
    return bits.ravel()


ASSIGNMENTS = {"DM1": labels(range(12)), "DM4": labels([]),
               "control": labels([0, 1, 4, 5, 8, 9])}


def schedules():
    return np.stack([labels(c) for c in combinations(range(12), 6)])


def unit(x):
    x = np.sqrt(np.asarray(x, dtype=float))
    norm = np.linalg.norm(x, axis=-1, keepdims=True)
    return x / np.where(norm > 0, norm, 1)


def eligible(features, bits):
    """Validate all schedules at this target via the 24 x 24 Gram matrix.

    For equal class sizes, a positive dot product of (x - midpoint) and
    (reward centroid - omission centroid) means nearer the reward centroid.
    Each group of four trials shares a seed and leaves the fit together.
    """
    gram = features @ features.T
    valid = np.ones(len(bits), dtype=bool)
    signs = 2. * bits - 1
    nonzero = np.diag(gram) > 0
    for fold in range(6):
        hold = np.arange(24) // 4 == fold
        fit = ~hold
        scores = (gram[hold][:, fit] - gram[fit][:, fit].mean(axis=0)) @ signs[:, fit].T
        valid &= (scores.T * signs[:, hold] > TOL).all(axis=1)
        valid &= (bits[:, fit & nonzero]).any(axis=1)
        valid &= (~bits[:, fit & nonzero]).any(axis=1)
        if not valid.any():
            break
    return valid


class Detector:
    def __init__(self, train_prefix, weights, bits):
        self.models = []
        self.bits = bits
        for column in weights.T:
            idx = np.flatnonzero(column)
            x = unit(train_prefix[:, idx])
            enabled = eligible(x, bits)
            self.models.append((idx, x, enabled))

    def predict(self, prefix):
        """One or more causal prefix vectors. No seed, side, odour or future spikes."""
        prefix = np.atleast_2d(prefix)
        out = np.zeros((len(self.bits), len(prefix), len(self.models)), dtype=bool)
        for t, (idx, x, enabled) in enumerate(self.models):
            if not enabled.any():
                continue
            z = unit(prefix[:, idx])
            gram = (z - x.mean(axis=0)) @ x.T
            score = (2.*self.bits[enabled] - 1) @ gram.T
            out[enabled, :, t] = (score > TOL) & np.any(z, axis=1)
        return out


def train():
    counts, prefix, _, kc, targets = read("baseline", SEEDS[:6])
    return (counts[..., kc].reshape(24, -1), prefix.reshape(24, -1),
            kc, targets, connectivity(kc, targets))


def count_rule(full, reward):
    r = full[reward].sum(axis=0)
    u = full[~reward].sum(axis=0)
    return 1 - np.exp(-3 * np.maximum(r-u, 0) / (r+u+1))


class Expression:
    def __init__(self, brain, case):
        mode, assignment = case.split("_")
        assert mode in ("local", "count", "protect")
        full, prefix, kc, targets, (weights, mask, i, j) = train()
        np.testing.assert_array_equal(kc, brain.kc)
        np.testing.assert_array_equal(mask, brain.plastic)
        self.brain, self.mode = brain, mode
        self.edges = np.flatnonzero(mask)
        self.base = np.asarray(brain.synapses.w_[:])[mask].copy()
        self.j = j
        bits = ASSIGNMENTS[assignment]
        if mode == "count":
            self.scale = 1 - count_rule(full, bits)[i]
        else:
            self.detector = Detector(prefix, weights, bits[None])
            active = (full[bits] > 0).any(axis=0)
            if mode == "protect":
                active &= ~(full[~bits] > 0).any(axis=0)
            self.active = active[i]

    def before(self):
        if self.mode == "count":
            self.brain.synapses.w_[self.edges] = self.base * self.scale

    def after(self, prefix, sd, o, j, tag="49z"):
        if self.mode == "count":
            return
        with np.load(RESULTS / f"exp{tag}_baseline_{sd}.npz") as ref:
            np.testing.assert_array_equal(prefix, ref["prefix"][j, o])
        self.apply_prefix(prefix)

    def apply_prefix(self, prefix):
        """Apply the detector to a live KC observation without replay I/O."""
        opened = self.detector.predict(prefix)[0, 0]
        self.brain.synapses.w_[self.edges] = self.base * (1 - .8 * (self.active & opened[self.j]))


def prepare(brain, case):
    return Expression(brain, case)
