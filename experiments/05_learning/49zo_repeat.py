"""49zo. Three-sample diagnostic with overlapping windows."""
from importlib import import_module

import numpy as np
import pandas as pd


def integrate(bank):
    out = bank.copy()
    out[..., :2] = np.mean([np.roll(bank[..., :2], -offset, axis=0) for offset in range(3)], axis=0)
    return out


if __name__ == "__main__":
    check = import_module("49zh_validate").check
    bank = np.load("results/exp49zl_fresh.npy")
    combined = integrate(bank)
    df = pd.DataFrame({"start": range(10)})
    for name, arr in [("single", bank), ("triple", combined)]:
        for i, label in enumerate(["opposite", "matched"], 1):
            df[name+"_"+label] = arr[:, i, 0, 0, 1, 1]
    print(df.round(3).to_string(index=False))
    df.to_csv("docs/49zo-scores.csv", index=False)
    ok = True
    for near in (0, 1):
        for j in (0, 1):
            passed = check(combined[:, :, near, :, :, j].swapaxes(0, 1), j == 0)
            print("near", near, "score", j, passed)
            ok = ok and passed
    if ok:
        np.save("results/exp49zl_triple.npy", combined)
