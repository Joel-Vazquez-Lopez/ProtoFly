"""Input accounting for 49z. Run after all baseline files are complete."""
from importlib import import_module

import numpy as np

policy = import_module("49z_policy")


def losses(detector, full, obs, late, weights, shared):
    """Return schedule × trial losses and shared-cell components in synapse-spikes."""
    opened = detector.predict(obs)
    totals = np.zeros(opened.shape[:2])
    parts = np.zeros_like(totals)
    for k in np.flatnonzero(opened.any(axis=(1, 2))):
        active = full[detector.bits[k]].any(axis=0)
        factors = .8 * weights * active[:, None]
        totals[k] = (opened[k] * (late @ factors)).sum(axis=-1)
        parts[k] = (opened[k] * (late @ (factors * shared[:, None]))).sum(axis=-1)
    return totals, parts, opened


def report():
    full, prefix, kc, targets, (weights, mask, _, _) = policy.train()
    counts, test, _, test_kc, test_targets = policy.read("baseline", policy.SEEDS[6:])
    np.testing.assert_array_equal(kc, test_kc)
    np.testing.assert_array_equal(targets, test_targets)
    test = test.reshape(24, -1)
    scored = counts[..., kc].reshape(24, -1)
    shared = full[::2].any(axis=0) & full[1::2].any(axis=0)
    bits = np.vstack([*policy.ASSIGNMENTS.values(), *policy.schedules()])
    model = policy.Detector(prefix, weights, bits)
    total, part, opened = losses(model, full, test, scored-test, weights, shared)
    base = (scored @ weights.sum(axis=-1)).reshape(12, 2)
    assert (base > 0).all() and (scored >= test).all()
    pooled = total.reshape(len(bits), 12, 2).sum(axis=1)/base.sum(axis=0)
    shared_loss = part.reshape(len(bits), 12, 2).sum(axis=1)/base.sum(axis=0)
    ok = bool(pooled[3:].max() < .10)
    print("shared", shared.sum(), "edges", mask.sum())
    print("control", pooled[2], "balanced", len(bits)-3, "max", pooled[3:].max(axis=0),
          "nonzero schedules", (pooled[3:] > 0).any(axis=1).sum())
    for k, name in enumerate(("DM1", "DM4")):
        old = policy.count_rule(full, bits[k]) * weights.sum(axis=-1)
        prior = (scored @ old).reshape(12, 2).sum(axis=0)/base.sum(axis=0)
        old_shared = (scored @ (old * shared)).reshape(12, 2).sum(axis=0)/base.sum(axis=0)
        pair = total[k].reshape(12, 2)/base
        gap = (pair[:, k] - pair[:, 1-k]).reshape(6, 2)
        passed = (shared_loss[k,k] >= old_shared[k] and pooled[k,k] >= prior[k] and
                  pooled[k,1-k] <= .5 * prior[1-k] and pooled[k,1-k] < .05 and
                  (gap > 0).all() and (gap.mean(axis=0) > 0).all())
        ok &= bool(passed)
        print(name, "enabled", sum(m[2][k] for m in model.models),
              "open per odour", opened[k].reshape(12, 2, -1).sum(axis=(0, 2)))
        for j, kind in enumerate(("count", "local")):
            overall, subset = (prior, old_shared) if j == 0 else (pooled[k], shared_loss[k])
            print(f"| {name} | {kind} | {overall[k]:.3%} | {subset[k]:.3%} | "
                  f"{overall[1-k]:.3%} | {subset[1-k]:.3%} |")
        print(name, "gaps L/R in points", np.round(gap * 100, 2).tolist(), "pass", bool(passed))
    print("Input gate", ok)
    return ok


if __name__ == "__main__":
    report()
