"""49l supplement. Replay controller arithmetic on counts, without simulating a body."""
from importlib import import_module

import numpy as np

replay = import_module("49l_analyse")


def controller(windows, initial):
    # Axes before the last two are independent trials.
    left, right, walk_l, walk_r = np.moveaxis(windows, -2, 0)
    drive = np.minimum(1, (walk_l + walk_r) / 8)
    command = np.clip(.4 * (left - right), -1, 1)
    walking = np.full(command.shape[:-1], initial, dtype=bool)
    low = np.zeros_like(walking, dtype=int)
    filtered = np.zeros_like(walking, dtype=float)
    gate = np.zeros_like(command, dtype=bool)
    average = np.zeros_like(command)
    ratio = .05 / .1
    decay = np.exp(-ratio)
    for k in range(command.shape[-1]):
        level = drive[..., k]
        low = np.where(level < .25, low + 1, 0)
        walking = (walking & (low < 2)) | (level >= .5)
        gate[..., k] = walking
        target = command[..., k]
        average[..., k] = target + (filtered - target) * (1 - decay) / ratio
        filtered = target + (filtered - target) * decay
    return gate, average


def report():
    _, windows, _, _ = replay.load_trials()
    print("| Start | Odour | Walking windows A → B | Ungated A → B | Gated A → B | Δ | Negative |")
    print("|---|---|---:|---:|---:|---:|---:|")
    for start in (True, False):
        gate, average = controller(windows, start)
        gated = (gate * average).mean(axis=-1)
        diff = gated[:, 1] - gated[:, 0]
        for j, odour in enumerate(("DM1", "DM4")):
            a, b = gate[:, :, j].sum(axis=(0, 2))
            u, v = average[:, :, j].mean(axis=(0, 2))
            p, q = gated[:, :, j].mean(axis=0)
            print(f"| {'Walking' if start else 'Stopped'} | {odour} | {a} → {b} | "
                  f"{u:+.4f} → {v:+.4f} | {p:+.4f} → {q:+.4f} | {q-p:+.4f} | "
                  f"{(diff[:, j]<0).sum()} |")
        passed = ((gate[:, :, 0].mean(axis=(0, 2)) >= .5).all() and
                  diff[:, 0].mean() <= -.05 and (diff[:, 0]<0).sum() >= 10 and
                  abs(diff[:, 1].mean()) < .05)
        if passed:
            print("Passed for initial walking =", start)


if __name__ == "__main__":
    report()
