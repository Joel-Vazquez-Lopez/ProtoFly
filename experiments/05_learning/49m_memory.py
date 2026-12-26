"""49m. Run from repository root after 49l. Only condition A is used."""
from importlib import import_module

import numpy as np

replay = import_module("49l_analyse")


def schedule(training, rewarded):
    """Rewarded is 0 for DM1, 1 for DM4, None for alternating control."""
    for k, pair in enumerate(training):
        assignment = k % 2 if rewarded is None else rewarded
        for o in (k % 2, 1 - k % 2):
            yield pair[o], o == assignment


def depression(events):
    trace = 0
    for counts, reward in events:
        trace = trace + (1 if reward else -1) * (counts > 0)
    return 1 - np.exp(-3 * np.maximum(trace / 6, 0) ** 2)


def memories(baseline, kc):
    return [depression(schedule(baseline[:6, :, kc], label)) for label in (0, 1, None)]


def score(test, weights, d):
    drive = test * weights
    assert (drive.sum(axis=-1) > 0).all()
    return (drive * d).sum(axis=-1) / drive.sum(axis=-1)


def report():
    counts, _, kc, targets = replay.load_trials()
    baseline = counts[:, 0]
    with np.load("results/exp49j.npz") as old:
        mask = np.isin(old["post"], targets)
        weights = np.bincount(old["pre"][mask], weights=abs(old["signed"][mask]),
                              minlength=baseline.shape[-1])[kc]
        historical = np.isin(kc, old["selected"]).astype(float)
    changes = memories(baseline, kc) + [historical]
    fractions = np.stack([score(baseline[6:, :, kc], weights, d) for d in changes])
    control = abs(np.diff(fractions[2].mean(axis=0)).item()) < .05
    print("| Reward | KCs with d>0 | With nonzero target input | DM1 removed | DM4 removed | Gate |")
    print("|---|---:|---:|---:|---:|---|")
    for j, (name, d, values) in enumerate(zip(("DM1", "DM4", "Alternating", "49j deletion"),
                                              changes, fractions)):
        left, right = values.mean(axis=0)
        if j < 2:
            gap = values[:, j] - values[:, 1-j]
            passed = control and gap.mean() >= .1 and np.all(gap > 0)
            gate = "pass" if passed else "fail"
        else:
            gate = ("pass" if control else "fail") if j == 2 else "reference"
        print(f"| {name} | {(d>0).sum()} | {((d>0)&(weights>0)).sum()} | "
              f"{left:.2%} | {right:.2%} | {gate} |")
    print()
    print("| Seed | DM1 reward | DM4 reward | Alternating | 49j deletion |")
    print("|---|---:|---:|---:|---:|")
    for sd, row in zip(replay.SEEDS[6:], fractions.transpose(1, 0, 2)):
        print(f"| {sd} | " + " | ".join(f"{u:.2%} / {v:.2%}" for u, v in row) + " |")


if __name__ == "__main__":
    report()
