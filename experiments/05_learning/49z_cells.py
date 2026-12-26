"""49z. Independent distance checks and paired per-target accounting."""
from importlib import import_module

import numpy as np
import pandas as pd

policy = import_module("49z_policy")


def verify(obs, weights, bits, test, model, opened):
    """Check the Gram calculation with direct distances, dropping a full seed per fold."""
    for j in range(weights.shape[1]):
        ids = np.flatnonzero(weights[:, j])

        def coordinates(x):
            f = np.sqrt(x[:, ids].astype(float))
            return f / np.maximum(1, np.linalg.norm(f, axis=1, keepdims=True))

        x = coordinates(obs)
        valid = np.ones(len(bits), bool)
        for k in range(6):
            hold = np.arange(24)//4 == k
            active = np.flatnonzero(valid)
            if not len(active):
                break
            r = bits[active][:, ~hold]
            rm = r.astype(float) @ x[~hold]/10
            um = (~r).astype(float) @ x[~hold]/10
            valid[active] &= np.any(rm, axis=1) & np.any(um, axis=1)
            for i in np.flatnonzero(hold):
                dr = ((x[i]-rm)**2).sum(axis=1)
                du = ((x[i]-um)**2).sum(axis=1)
                valid[active] &= np.where(bits[active, i], dr+1e-12 < du, du+1e-12 < dr)
        np.testing.assert_array_equal(valid, model.models[j][2])
        y = coordinates(test)
        for k in np.flatnonzero(valid):
            r = x[bits[k]].mean(axis=0)
            u = x[~bits[k]].mean(axis=0)
            nearer = ((y-r)**2).sum(axis=1)+1e-12 < ((y-u)**2).sum(axis=1)
            np.testing.assert_array_equal(opened[k, :, j], nearer & y.any(axis=1))


def report():
    full, obs, kc, targets, (weights, *_) = policy.train()
    bits = np.vstack([*policy.ASSIGNMENTS.values(), *policy.schedules()])
    model = policy.Detector(obs, weights, bits)
    base, test, motor, _, _ = policy.read("baseline", policy.SEEDS[6:])
    test = test.reshape(24, -1)
    opened = model.predict(test)
    verify(obs, weights, bits, test, model, opened)
    enabled = np.array([m[2][0] for m in model.models])
    np.testing.assert_array_equal(enabled, [m[2][1] for m in model.models])
    baseline = base[..., targets].sum(axis=(0, 1))
    delta = []
    for k, name in enumerate(policy.ASSIGNMENTS):
        response, _, windows, _, _ = policy.read("local_"+name, policy.SEEDS[6:])
        active = full[bits[k]].any(axis=0)
        changed = (opened[k] & (weights[active].sum(axis=0) > 0)).any(axis=1).reshape(6, 2, 2)
        np.testing.assert_array_equal(response[~changed], base[~changed])
        np.testing.assert_array_equal(windows[~changed], motor[~changed])
        print(name, "unchanged trials", (~changed).sum())
        if k == 2:
            continue
        loss = baseline - response[..., targets].sum(axis=(0, 1))
        delta.append(loss[k])
        a, b = loss[:, enabled].sum(axis=1), loss[:, ~enabled].sum(axis=1)
        np.testing.assert_array_equal(a+b, loss.sum(axis=1))
        print(name, "eligible losses", a, "other losses", b)
    roots = np.load(policy.RESULTS / "exp49j.npz")["roots"][targets]
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t", usecols=["root_id", "side", "cell_type"]).set_index("root_id").loc[roots]
    for i in np.argsort(ann.cell_type.to_numpy(), kind="stable"):
        row = ann.iloc[i]
        counts = opened[:2, :, i].reshape(2, 12, 2).sum(axis=1)
        print(f"| {row.cell_type} {row.side[0].upper()} | {roots[i]} | {'yes' if enabled[i] else 'no'} | "
              f"{counts[0,0]} / {counts[0,1]} | {counts[1,0]} / {counts[1,1]} | "
              f"{baseline[0,i]} / {baseline[1,i]} | {delta[0][i]} / {delta[1][i]} |")


if __name__ == "__main__":
    report()
