"""49zt. Episodic contact learning with no assignment-specific neural inputs."""
import argparse
import csv
from importlib import import_module
from itertools import product

import numpy as np

loop = import_module("49zl_loop")
choice = import_module("49zm_choice")


class Memory:
    def __init__(self):
        self.trace = None

    def choose(self, observations):
        vectors = np.sqrt(np.asarray(observations, float))
        vectors /= np.maximum(1, np.linalg.norm(vectors, axis=1, keepdims=True))
        scores = np.zeros(2) if self.trace is None else vectors @ self.trace
        selected = int(scores[1] > scores[0])
        return selected, vectors[selected].copy(), scores

    def contact(self, vector, mn9):
        self.trace = vector.copy() if mn9 >= 30 else -vector.copy()


def prepare():
    from protofly.agents.conditional_readout import ConditionalReadout
    roots = np.load("results/exp49j.npz")["roots"]
    reader = ConditionalReadout("docs/49zk-weights.csv", dict(zip(roots, range(len(roots)))), branch="mixed")
    sensory, features = [], []
    for cohort, start in [("49zl", 490601), ("49zq", 490801)]:
        rows, kc = [], []
        for sd in range(start, start+10):
            banks = []
            for name, seed in [("far", sd), ("near", sd-100)]:
                with np.load(f"results/exp{cohort}_{name}_baseline_{seed}.npz") as r:
                    counts = r["counts"]
                    if name == "far":
                        kc.append(counts[..., r["kc"]])
                    w = r["windows"][..., 2:, :].sum(-2)
                    side = np.array([[reader.observe(x).side_score for x in group] for group in counts])
                    banks.append(np.concatenate([side[..., None], np.ones_like(side[..., None]), w], axis=-1))
            rows.append(banks)
        sensory.append(rows)
        features.append(kc)
    with open("results/exp45_lesion_trials.csv") as f:
        trials = list(csv.DictReader(f))
    taste = [[int(r["mn9"]) for r in trials if r["cond"] == c] for c in ("bpn_odour", "bpn_odour_sugar")]
    assert np.shape(taste) == (2, 5)
    np.savez_compressed("results/exp49zt_inputs.npz", sensory=sensory, features=features, taste=taste)


def simulate(tag="49zt"):
    with np.load(f"results/exp{tag}_inputs.npz") as data:
        sensory, features, taste = [data[k] for k in ("sensory", "features", "taste")]
    body = loop.Physics()
    with open(f"docs/{tag}-trials.csv", "w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow("start initial arm trial layout first_sample sugar chosen contact ms up mn9 updated correct".split())
        for start, initial, arm in product(range(10), (0, 1), ("learn", "never", "freeze")):
            memory = Memory()
            for t in range(12):
                layout = (start+t)%2
                order = [(start+t//2)%2, 1-(start+t//2)%2]
                sugar = initial ^ int(t >= 6)
                k = t%2, (start+t)%10
                obs = [features[k][layout ^ o, o] for o in order]
                index, vector, _ = memory.choose(obs)
                selected = order[index]
                goals = choice.geometry(layout)
                trajectory = loop.run(body, sensory[k][:, :, selected], goals[selected], "matched")
                distances = np.linalg.norm(np.array([r[5:7] for r in trajectory])[:, None]-goals, axis=-1)
                hits = np.flatnonzero(distances.min(1) <= 5)
                stop = int(hits[0]) if len(hits) else len(trajectory)-1
                contact = int(distances[stop].argmin()) if len(hits) else -1
                mn9 = int(taste[int(contact == sugar), (start+t)%5]) if contact >= 0 else -1
                update = contact >= 0 and (arm == "learn" or (arm == "freeze" and t < 6))
                if update:
                    memory.contact(vector, mn9)
                writer.writerow([start, initial, arm, t+1, layout, order[0], sugar, selected,
                                 contact, 50*(stop+1), min(r[8] for r in trajectory[:stop+1]),
                                 mn9, int(update), int(contact == sugar)])
            stream.flush()
        print("physical prefixes", len(body.cache))


def report(tag="49zt"):
    import pandas as pd
    df = pd.read_csv(f"docs/{tag}-trials.csv")
    assert len(df) == 720 and not df.duplicated(["start", "initial", "arm", "trial"]).any()
    assert (df.correct == (df.contact == df.sugar)).all()
    assert ((df.contact < 0) == (df.mn9 < 0)).all()
    assert (df.updated == ((df.contact >= 0) & ((df.arm == "learn") |
            ((df.arm == "freeze") & (df.trial <= 6))))).all()
    print(df.groupby(["arm", "trial"]).correct.sum().unstack())
    print(df.assign(timeout=df.contact < 0).groupby("arm")[["correct","timeout"]].sum())
    a = df[df.arm == "learn"]
    recovery = a[a.trial.between(7, 9)].groupby(["initial", "start"]).correct.max().groupby(level=0).sum()
    print("recovery", recovery, "min up", df.up.min())
    ok = recovery.min() >= 8 and df.up.min() >= .8
    for start in [3, 9]:
        late = df[df.trial.between(start, start+3)]
        scores = late.groupby(["arm", "initial"]).correct.mean().unstack()
        print(start, scores)
        ok = ok and scores.loc["learn"].min() >= .8 and (scores.loc["learn"]-scores.loc["never"]).mean() >= .25
        if start == 9:
            ok = ok and (scores.loc["learn"]-scores.loc["freeze"]).mean() >= .25
    print("pass", ok)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "simulate", "report"])
    globals()[parser.parse_args().action]()
