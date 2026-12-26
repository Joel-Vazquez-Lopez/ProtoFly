"""49zh. Evaluate the locked models and emit inference-only motor inputs."""
from importlib import import_module

import numpy as np
import pandas as pd

h = import_module("49zh_active")
v = h.v


def predict(counts, model):
    return (counts[..., model["index"].to_numpy()]-model.center.to_numpy()) @ model.beta.to_numpy()


def check(score, side=False):
    pred = score > 0
    expected = np.zeros_like(pred)
    if side:
        expected[:, :, 0] = True
    else:
        expected[1, :, :, 0] = True
        expected[2, :, :, 1] = True
    correct = pred == expected
    hits = correct[1:].sum(1)
    passed = hits.sum() >= 72 and hits.min() >= 8 and correct[0].sum() >= 36
    print("correct by assignment (L1 L4 R1 R4)", hits.reshape(2, 4), "baseline", correct[0].sum())
    if not side:
        matched, opposite = v.pair(score[1], score[2]), v.pair(score[2], score[1])
        wins = ((matched-opposite).mean((1, 2)) > 0).sum()
        switches = ((matched > 0) & (opposite <= 0)).sum(0)
        passed = passed and wins == 10 and switches.min() >= 8
        print("wins", wins, "switches", switches.ravel())
    return bool(passed)


def main():
    idx = pd.read_csv(v.s.LOCK)["index"].to_numpy()
    c, targets, _ = v.records("49zh", h.SEEDS, idx)
    v.memory(c, targets)
    routes = pd.read_csv(h.PATHS)
    diff = (v.pair(c[1], c[2])-v.pair(c[2], c[1])).mean(0)
    routes["test_min"] = (diff[..., routes["index"].to_numpy()]*routes.sign.to_numpy()).min((0, 1))
    print("paths retained", (routes.groupby("end").test_min.min() >= .5).sum())
    routes.to_csv("docs/49zh-path-test.csv", index=False)
    evaluate(c, h.SEEDS, "49zh", h.LOCK, "49zh", ("descending", "direct"))


def evaluate(c, seeds, tag, lock, output, priority, export=True):
    models = pd.read_csv(lock)
    roots = np.load("results/exp49j.npz")["roots"]
    np.testing.assert_array_equal(roots[models["index"].to_numpy()], models.root)
    scores, passed = {}, {}
    for key, model in models.groupby("model"):
        print(key)
        scores[key] = predict(c, model)
        passed[key] = check(scores[key], key == "side")
        print("pass", passed[key])
    table = pd.MultiIndex.from_product([v.CASES, seeds, list("LR"),
                                        h.p.trials.OD], names=["case", "seed", "source", "odour"]).to_frame(index=False)
    for name, score in scores.items():
        table[name] = score.ravel()
    table.to_csv(f"docs/{output}-scores.csv", index=False)
    branch = next((k for k in priority if passed.get(k)), "")
    if export and passed["side"] and branch:
        from protofly.agents.conditional_readout import ConditionalReadout
        readout = ConditionalReadout(lock, dict(zip(roots, range(len(roots)))), branch=branch)
        for i in np.ndindex(c.shape[:-1]):
            decision = readout.observe(c[i])
            np.testing.assert_allclose([decision.side_score, decision.match_score],
                                       [scores["side"][i], scores[branch][i]], atol=1e-10)
            assert decision.turn_target() == import_module("49zi_body").target(
                scores["side"][i] > 0, scores[branch][i] > 0, False)
        w = np.stack([h.p.read(case, seeds, tag)[2] for case in v.CASES])
        np.savez_compressed(f"results/exp{output}_decisions.npz", branch=branch, left=scores["side"] > 0,
                            matched=scores[branch] > 0, walk=w[..., 2:, :])
        print("selected", branch)


if __name__ == "__main__":
    main()
