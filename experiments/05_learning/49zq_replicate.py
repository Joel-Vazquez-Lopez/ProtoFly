"""49zq. Reapply the locked response models, then run original physical assays."""
import argparse
from importlib import import_module

import numpy as np


def prepare():
    bank = import_module("49zl_bank").export(True, replication=True)
    combined = import_module("49zo_repeat").integrate(bank)
    check = import_module("49zh_validate").check
    ok = True
    for near in (0, 1):
        for j in (0, 1):
            passed = check(combined[:, :, near, :, :, j].swapaxes(0, 1), j == 0)
            print("combined near", near, "score", j, passed)
            ok = ok and passed
    if ok:
        np.save("results/exp49zl_rep3.npy", combined)
    print("Triplet qualification", ok)


def table(tag):
    """Small derived input table, sufficient to repeat body trials without Brian2."""
    import pandas as pd
    bank = np.load(f"results/exp49zl_{tag}.npy")
    index = pd.MultiIndex.from_product([range(10), range(3), range(2), range(2), range(2)],
                                      names=["start", "assignment", "near", "side", "odor"])
    columns = ["side_score", "match_score"]+[f"walk{i}" for i in range(18)]
    pd.DataFrame(bank.reshape(-1, 20), index=index, columns=columns).to_csv(f"docs/49zq-{tag}-inputs.csv")


def restore(tag):
    import csv
    from pathlib import Path
    with open(f"docs/49zq-{tag}-inputs.csv", newline="") as stream:
        reader = csv.reader(stream)
        next(reader)
        rows = list(reader)
    data = np.empty((10, 3, 2, 2, 2, 20))
    assert len(rows) == 240
    for i, row in zip(np.ndindex(data.shape[:-1]), rows):
        assert tuple(map(int, row[:5])) == i
        data[i] = np.asarray(row[5:], float)
    assert np.isfinite(data).all()
    gait = np.loadtxt("docs/49zq-gait.csv", delimiter=",").ravel()
    target = Path("results/exp42c_best.npy")
    target.parent.mkdir(exist_ok=True)
    if target.exists():
        np.testing.assert_array_equal(gait, np.load(target))
    else:
        np.save(target, gait)
    path = Path(f"results/exp49zl_{tag}.npy")
    if path.exists():
        np.testing.assert_array_equal(data, np.load(path))
    else:
        path.parent.mkdir(exist_ok=True)
        np.save(path, data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "single", "choice", "report", "restore", "table"])
    parser.add_argument("--tag", choices=["rep", "rep3", "fresh", "triple", "dev"], default="rep")
    args = parser.parse_args()
    if args.action == "prepare":
        prepare()
    elif args.action == "table":
        table(args.tag)
        restore(args.tag)
    elif args.action == "restore":
        restore(args.tag)
    elif args.action == "report":
        for module in ("49zl_report", "49zm_report"):
            import_module(module).report(args.tag)
    else:
        module = "49zl_loop" if args.action == "single" else "49zm_choice"
        import_module(module).main(args.tag)
