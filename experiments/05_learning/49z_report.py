"""Paired 49z results, using full-window spikes including the prefix."""
import argparse
from importlib import import_module

import numpy as np

policy = import_module("49z_policy")
SEEDS = policy.SEEDS[6:]


def summaries(case):
    counts, prefix, windows, _, targets = policy.read(case, SEEDS)
    motor = windows.sum(axis=-1)
    mb = counts[..., targets].sum(axis=-1)
    if case.startswith(("local_", "protect_")):
        ref, ref_prefix, _, _, _ = policy.read("baseline", SEEDS)
        np.testing.assert_array_equal(prefix, ref_prefix)
        for k, sd in enumerate(SEEDS):
            with np.load(policy.RESULTS / f"exp49z_baseline_{sd}.npz") as baseline:
                np.testing.assert_array_equal(windows[k, ..., :4], baseline["windows"][..., :4])
    for j, odour in enumerate(("DM1", "DM4")):
        blocks = (mb, motor[..., 0]-motor[..., 1], motor[..., 2:].sum(axis=-1))
        values = [b[:, :, j].mean(axis=0) for b in blocks]
        print(f"| {case} | {odour} | " + " | ".join(f"{l:.2f} / {r:.2f}" for l,r in values) + " |")
    return mb.reshape(12, 2)


def evaluate(base, count, local, control):
    total = base.sum(axis=0)
    assert (total > 0).all()
    loss = np.array([total - c.sum(axis=1) for c in (count, local)])
    okay = []
    for j in (0, 1):
        a, b = loss[:, j]
        k = 1-j
        okay.append(bool(10*b[j] >= 3*total[j] and 10*abs(b[k]) < total[k] and
                         (local[j,:,j] < base[:,j]).sum() >= 10 and
                         b[j] >= a[j] and 2*abs(b[k]) <= abs(a[k])))
    okay.append(bool((10*abs(control.sum(axis=0)-total) < total).all()))
    return okay


def report(protect=False):
    base = summaries("baseline")
    count, local = [np.stack([summaries(mode+"_"+reward) for reward in ("DM1", "DM4")])
                    for mode in ("count", "local")]
    control = summaries("local_control")
    gates = evaluate(base, count, local, control)
    print("Gates DM1, DM4, control", gates)
    for k, name in enumerate(("DM1", "DM4")):
        for mode, block in (("count", count[k]), ("local", local[k])):
            print(mode, name, "loss (%)", 100*(1-block.sum(axis=0)/base.sum(axis=0)),
                  "lower", (block < base).sum(axis=0))
    print("control loss (%)", 100*(1-control.sum(axis=0)/base.sum(axis=0)))
    blocks = [base, *count, *local, control]
    if protect:
        assert all(gates)
        for k, name in enumerate(("DM1", "DM4")):
            protected = summaries("protect_"+name)
            blocks.append(protected)
            gain = (protected[:,k] - local[k,:,k]).sum()
            print(name, "shared contribution (points)", 100*gain/base[:,k].sum(),
                  "pass", bool(20*gain >= base[:, k].sum()))
    for i, row in enumerate(zip(*blocks)):
        print(f"| {SEEDS[i//2]} {'LR'[i%2]} | " + " | ".join(f"{u} / {v}" for u,v in row) + " |")
    return all(gates)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--protect", action="store_true")
    report(parser.parse_args().protect)
