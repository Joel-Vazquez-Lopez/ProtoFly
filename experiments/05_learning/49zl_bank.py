"""Export observed sensory responses without giving stimulus labels to the actuator."""
import argparse
from importlib import import_module

import numpy as np
import pandas as pd
from protofly.agents.conditional_readout import ConditionalReadout

k = import_module("49zk_mixed")
h, v = k.h, k.h.v


def export(fresh, replication=False):
    roots = np.load("results/exp49j.npz")["roots"]
    readout = ConditionalReadout(k.LOCK, dict(zip(roots, range(len(roots)))), branch="mixed")
    banks = [("49zk", k.SEEDS), ("49zh", h.SEEDS)]
    if fresh:
        banks = [("49zl_far", range(490601, 490611)), ("49zl_near", range(490501, 490511))]
    if replication:
        banks = [("49zq_far", range(490801, 490811)), ("49zq_near", range(490701, 490711))]
    rows = []
    for tag, seeds in banks:
        c, targets, _ = v.records(tag, seeds, pd.read_csv(v.s.LOCK)["index"].to_numpy())
        print(tag)
        try:
            v.memory(c, targets)
        except AssertionError:
            print("MBON gate failed")
        scores = np.array([[d.side_score, d.match_score] for x in c.reshape(-1, c.shape[-1])
                           for d in [readout.observe(x)]]).reshape(*c.shape[:-1], 2)
        for j in (0, 1):
            print(("side", "match")[j], k.val.check(scores[..., j], j == 0))
        w = np.stack([h.p.read(case, seeds, tag)[2][..., 2:, :].sum(-2) for case in v.CASES])
        rows.append(np.concatenate([scores, w], axis=-1))
    # seed, assignment, near, source side, odour, features
    data = np.stack(rows).transpose(2, 1, 0, 3, 4, 5)
    name = "rep" if replication else "fresh" if fresh else "dev"
    np.save(f"results/exp49zl_{name}.npy", data)
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    export(parser.parse_args().fresh)
