"""49za. Evaluate the unchanged local detectors on half-strength stimuli."""
from importlib import import_module

import numpy as np

policy = import_module("49z_policy")
SEEDS = policy.trials.TRANSFER_SEEDS


def report():
    full, train_prefix, kc, targets, (weights, *_) = policy.train()
    bits = np.stack(list(policy.ASSIGNMENTS.values()))
    detector = policy.Detector(train_prefix, weights, bits)
    base, obs, motor, ref_kc, ref_targets = policy.read("baseline", SEEDS, "49za")
    np.testing.assert_array_equal(kc, ref_kc)
    np.testing.assert_array_equal(targets, ref_targets)
    opened = detector.predict(obs.reshape(24, -1)).reshape(3, 6, 2, 2, -1)
    baseline = base[..., targets].sum(axis=-1)
    pairs = [baseline]
    gates = []
    for k, name in enumerate(policy.ASSIGNMENTS):
        counts = opened[k].sum(axis=(0, 1, 3))
        print(name, "activations", counts)
        if k == 2 and not counts.any():
            gates.append(True)
            continue
        post, prefix, windows, _, _ = policy.read("local_"+name, SEEDS, "49za")
        np.testing.assert_array_equal(obs, prefix)
        np.testing.assert_array_equal(motor[..., :4], windows[..., :4])
        active = full[bits[k]].any(axis=0)
        changed = (opened[k] & (weights[active].sum(axis=0) > 0)).any(axis=-1)
        np.testing.assert_array_equal(post[~changed], base[~changed])
        np.testing.assert_array_equal(windows[~changed], motor[~changed])
        output = post[..., targets].sum(axis=-1)
        pairs.append(output)
        total = baseline.sum(axis=(0, 1))
        lost = total-output.sum(axis=(0, 1))
        lower = (output < baseline).sum(axis=(0, 1))
        if k < 2:
            passed = (10*lost[k] >= 3*total[k] and 10*abs(lost[1-k]) < total[1-k]
                      and lower[k] >= 10)
        else:
            passed = (10*abs(lost) < total).all()
        gates.append(bool(passed))
        print(name, "loss", 100*lost/total, "lower", lower, "pass", bool(passed))
    print("Transfer", all(gates))
    for k, sd in enumerate(SEEDS):
        for j, side in enumerate("LR"):
            print(f"| {sd} {side} | " + " | ".join(f"{p[k,j,0]} / {p[k,j,1]}" for p in pairs) + " |")


if __name__ == "__main__":
    report()
