"""Compare 49n frozen-weight replays with the matched 49l baseline."""
from importlib import import_module

import numpy as np

memory = import_module("49m_memory")


def evaluate(a, b, reward):
    total = a.sum(axis=0)
    delta = (b-a).sum(axis=0)
    assert (total > 0).all()
    loss = -delta / total
    if reward == 2:
        return loss, bool((10 * abs(delta) < total).all())
    other = 1 - reward
    return loss, bool(-10*delta[reward] >= 3*total[reward] and
                      10*abs(delta[other]) < total[other] and
                      (b[:, reward] < a[:, reward]).sum() >= 5)


def report():
    counts, _, kc, targets = memory.replay.load_trials()
    motor = np.load("results/exp49l_49103.npz")["motor"]
    baseline = counts[6:, 0]
    changes = memory.memories(counts[:, 0], kc)
    a = baseline[..., targets].sum(axis=-1)
    tests = []
    print("| Condition | Odour | MBON | DNa02 L | DNa02 R | DNg100 L | DNg100 R |")
    print("|---|---|---:|---:|---:|---:|---:|")
    for j, name in enumerate(("DM1", "DM4", "control")):
        blocks = []
        for sd in memory.replay.SEEDS[6:]:
            with np.load(f"results/exp49n_{name}_{sd}.npz") as rec:
                assert rec["seed"] == sd and rec["assignment"] == name
                np.testing.assert_array_equal(changes[j], rec["d"])
                blocks.append(rec["post"])
        post = np.stack(blocks)
        b = post[..., targets].sum(axis=-1)
        loss, passed = evaluate(a, b, j)
        tests.append((name, loss, passed, b))
        for o, odour in enumerate(("DM1", "DM4")):
            pairs = zip(np.r_[a[:, o].mean(), baseline[:, o, motor].mean(axis=0)],
                        np.r_[b[:, o].mean(), post[:, o, motor].mean(axis=0)])
            print(f"| {name} | {odour} | " + " | ".join(f"{u:.2f} → {v:.2f}" for u,v in pairs) + " |")
    print()
    print("| Seed | A | DM1 rewarded | DM4 rewarded | Alternating |")
    print("|---|---:|---:|---:|---:|")
    for i, sd in enumerate(memory.replay.SEEDS[6:]):
        print(f"| {sd} | " + " | ".join(f"{block[i,0]} / {block[i,1]}"
                                          for block in (a, *(t[3] for t in tests))) + " |")
    print()
    for name, loss, passed, b in tests:
        print(name, "loss", loss, "gate", passed, "lower", (b<a).sum(axis=0))


if __name__ == "__main__":
    report()
