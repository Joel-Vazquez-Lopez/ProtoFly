"""49y. Account for changes in the absolute KC input proxy from 49w and 49x."""
import numpy as np


def account(w, d, a, b):
    baseline = w @ a
    direct = w * d * a
    activity = w * (1-d) * (a-b)
    actual = baseline - (w * (1-d)) @ b
    np.testing.assert_allclose(direct.sum() + activity.sum(), actual, rtol=1e-10)
    return 100 * direct / baseline, 100 * activity / baseline, 100 * actual / baseline


def report():
    names = ("DM1", "DM4")
    kc = np.load("results/exp49l_49103.npz")["kc"]
    with np.load("results/exp49j.npz") as old:
        targets = old["sources"]
        mask = np.isin(old["post"], targets)
        weights = np.bincount(old["pre"][mask], weights=abs(old["signed"][mask]),
                              minlength=len(old["roots"]))[kc]
        roots = old["roots"][kc]
    train = np.stack([np.load(f"results/exp49w_{o}.npz")["activity"][:3].sum(axis=(0, 1))
                      for o in names])
    baseline = np.load("results/exp49x_baseline.npz")["counts"].sum(axis=(0, 1))
    for j, name in enumerate(names):
        rec = np.load(f"results/exp49x_{name}.npz")
        post = rec["counts"].sum(axis=(0, 1))
        d = rec["d"]
        group = 2 * (train[j] > 0) + (train[1-j] > 0)
        print(name, "training counts by group", np.bincount(group))
        for o, odour in enumerate(names):
            direct, activity, actual = account(weights, d, baseline[o,kc], post[o,kc])
            loss = 100 * (1 - post[o, targets].sum()/baseline[o, targets].sum())
            parts = np.bincount(group, weights=direct, minlength=4)
            print(f"| {name} | {odour} | {parts[3]:.3f} | {parts[2]:.3f} | "
                  f"{direct.sum():.3f} | {activity.sum():+.3f} | {actual:.3f} | {loss:.2f} |")
            if j != o:
                print("shared fraction", parts[3]/direct.sum())
                for i in np.argsort(-direct, kind="stable")[:5]:
                    print(f"| {name} | {roots[i]} | {train[j,i]} / {train[1-j,i]} | "
                          f"{baseline[o,kc[i]]} | {d[i]:.3f} | {direct[i]:.3f} |")


if __name__ == "__main__":
    report()
