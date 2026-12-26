"""49zb. Pair direction across source sides, controller commands and yaw."""
from importlib import import_module

import numpy as np

body = import_module("49z_body")
controller = import_module("49l_controller").controller


def summary(data, threshold):
    diff, _ = body.transfer(data)
    for row in diff:
        left, right = row.mean(axis=0)
        n = int((row > 0).sum())
        passed = n >= 10 and min(left, right) > 0 and row.mean() >= threshold
        yield f"{row.mean():+.3f} | {left:+.3f} / {right:+.3f} | {n}/12 | {'pass' if passed else 'fail'}"


def report():
    for tag, seeds in (("49z", body.SEEDS), ("49za", body.policy.trials.TRANSFER_SEEDS)):
        points = body.load_points(seeds, tag)
        yaw = body.metrics(points)[0]
        windows = np.stack([body.policy.read(name, seeds, tag)[2] for name in body.NAMES])
        gate, turn = controller(windows, True)
        raw = windows[..., 0, :] - windows[..., 1, :]
        toward = np.array([[1], [-1]])
        spikes = raw.sum(axis=-1) * toward
        command = (turn * gate).mean(axis=-1) * toward
        for stage, values, threshold in (("Spikes", spikes, 5), ("Command", command, .05),
                                         ("Yaw", yaw, .1)):
            for odour, line in zip(("DM1", "DM4"), summary(values, threshold)):
                print(f"| {tag} | {odour} | {stage} | {line} |")
        for j, name in enumerate(body.NAMES):
            print(tag, name, "saturated", (abs(.4*raw[j]) >= 1).mean(), "walking", gate[j].mean())


if __name__ == "__main__":
    report()
