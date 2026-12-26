"""49l. Run from repository root after 49l_replay.py."""
from pathlib import Path

import numpy as np
from scipy.stats import binom, t

SEEDS = tuple(range(49103, 49115))


def load_trials():
    with np.load("results/exp49j.npz") as old:
        sources = old["sources"]
        expected = np.r_[old["steering"], old["walking"]]
    blocks, windows = [], []
    for sd in SEEDS:
        with np.load(Path("results") / f"exp49l_{sd}.npz") as rec:
            assert rec["seed"] == sd
            assert set(rec["motor"][:2]) == set(expected[:2])
            assert set(rec["motor"][2:]) == set(expected[2:])
            if blocks:
                np.testing.assert_array_equal(kc, rec["kc"])
                np.testing.assert_array_equal(motor, rec["motor"])
            kc, motor = rec["kc"], rec["motor"]
            blocks.append(rec["counts"])
            windows.append(rec["windows"])
            np.testing.assert_array_equal(windows[-1].sum(-1), blocks[-1][..., motor])
    return np.stack(blocks), np.stack(windows), kc, sources


def interval(values):
    centre = np.mean(values)
    half = t.ppf(.975, len(values) - 1) * np.std(values, ddof=1) / np.sqrt(len(values))
    return f"{centre:+.2f} [{centre-half:+.2f}, {centre+half:+.2f}]"


def evaluate(mb, motor):
    # Axes: seed, condition, odour, then (for motor) cell.
    diff = motor[..., 0] - motor[..., 1]
    shift = diff[:, 1] - diff[:, 0]
    dm1, dm4 = shift.T
    gap = dm1 - dm4
    a, b = mb.sum(axis=0)
    upstream = bool(10*b[0] <= 7*a[0] and 10*abs(b[1]-a[1]) < a[1] and np.all(a > 0))
    steering = bool(dm1.mean() <= -5 and (dm1 < 0).sum() >= 10 and
                    abs(dm4.mean()) < 5 and (gap < 0).sum() >= 10)
    return upstream, steering, shift


def report():
    counts, windows, _, sources = load_trials()
    mb = counts[..., sources].sum(axis=-1)
    motor = windows.sum(axis=-1)
    upstream, steering, shift = evaluate(mb, motor)
    print("Upstream", upstream, "steering", steering, "joint", upstream and steering)
    print("| Seed | DM1 MBON A→B | DM4 MBON A→B | DM1 Δ(L−R) | DM4 Δ(L−R) | Difference |")
    print("|---|---:|---:|---:|---:|---:|")
    for sd, (a, b), (u, v) in zip(SEEDS, mb, shift):
        print(f"| {sd} | {a[0]}→{b[0]} | {a[1]}→{b[1]} | {u:+} | {v:+} | {u-v:+} |")
    print()
    for name, values in zip(("DM1", "DM4", "DM1−DM4"),
                            (*shift.T, shift[:, 0]-shift[:, 1])):
        wins = (values < 0).sum()
        print(name, interval(values), "negative", wins, "tail", binom.sf(wins-1, len(values), .5))
    print()
    print("| Odour | Population | A | B | Change | Paired Δ [95% interval] |")
    print("|---|---|---:|---:|---:|---:|")
    measures = (mb, *np.moveaxis(motor, -1, 0), motor[..., 2:].sum(-1),
                motor[..., 0]-motor[..., 1])
    for j, odour in enumerate(("DM1", "DM4")):
        for name, block in zip(("MBON", "DNa02 L", "DNa02 R", "DNg100 L", "DNg100 R",
                                "DNg100 total", "DNa02 L−R"), measures):
            a, b = block[:, :, j].T
            pct = f"{100*(b.sum()-a.sum())/a.sum():+.2f}%" if a.sum() > 0 and "−" not in name else "—"
            print(f"| {odour} | {name} | {a.mean():.2f} | {b.mean():.2f} | {pct} | {interval(b-a)} |")


if __name__ == "__main__":
    report()
