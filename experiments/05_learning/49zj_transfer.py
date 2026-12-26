"""49zj. Retrospective half-intensity test of the selected 49zh readout."""
from importlib import import_module

import numpy as np
import pandas as pd

val = import_module("49zh_validate")
h = val.h


def report():
    seeds = h.p.trials.TRANSFER_SEEDS
    trials = [h.p.read(case, seeds, "49za") for case in h.v.CASES]
    c = np.stack([r[0] for r in trials])
    models = pd.read_csv(h.LOCK)
    table = pd.MultiIndex.from_product([h.v.CASES, seeds, list("LR"), h.p.trials.OD],
                                       names=["case", "seed", "source", "odour"]).to_frame(index=False)
    ok = True
    scores = {}
    for key in ("side", "direct"):
        score = val.predict(c, models[models.model == key])
        scores[key] = score
        table[key] = score.ravel()
        expected = np.zeros_like(score, dtype=bool)
        if key == "side":
            expected[:, :, 0] = True
        else:
            expected[1, :, :, 0] = True
            expected[2, :, :, 1] = True
            m = h.v.pair(score[1], score[2])
            u = h.v.pair(score[2], score[1])
            switches = ((m > 0) & (u <= 0)).sum(0)
            hits = ((m-u).mean((1, 2)) > 0).sum()
            print("switches", switches, "seed wins", hits)
            ok = ok and hits == 6 and switches.min() >= 5
        correct = (score > 0) == expected
        counts = correct[1:].sum(1)
        print(key, counts, counts.sum(), "baseline", correct[0].sum())
        ok = ok and counts.min() >= 5 and counts.sum() >= 44 and correct[0].sum() >= 22
    table.to_csv("docs/49zj-scores.csv", index=False)
    print("qualified", ok)
    if ok:
        np.savez_compressed("results/exp49zj_decisions.npz", branch="direct", left=scores["side"] > 0,
                            matched=scores["direct"] > 0, walk=np.stack([r[2] for r in trials])[..., 2:, :])


if __name__ == "__main__":
    report()
