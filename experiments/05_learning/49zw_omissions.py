"""49zw. Compare accumulation to a matched zero carryover and 49zv."""
import argparse
import csv
from importlib import import_module
from itertools import product

import numpy as np

test = import_module("49zt_encounters")
ARMS = ("accumulate", "zero", "last", "never")


def eligibility(obs, choice):
    e = np.asarray(obs[choice], float)-obs[1-choice]
    return e/max(np.linalg.norm(e), 1.)


def update(w, e, mn9, carry=.6):
    if mn9 < 0:
        return w
    return carry*w + (e if mn9 >= 30 else -e)


def simulate(tag="49zw", alternative=None, drive=None):
    with np.load("results/exp49zu_inputs.npz") as data:
        sensory, features, taste = [data[k] for k in ("sensory", "features", "taste")]
    if alternative is not None:
        assert features.shape[:-1] == alternative.shape[:-1]
        features = alternative
    arms = ARMS if alternative is None else ("accumulate", "never")
    body = test.loop.Physics()
    cache = {}

    def walk(k, layout, chosen):
        key = (*k, layout, chosen)
        if key not in cache:
            goals = test.choice.geometry(layout)
            path = test.loop.run(body, sensory[k][:, :, chosen], goals[chosen], "matched")
            for r in path:
                distances = np.linalg.norm(goals-r[5:7], axis=1)
                if distances.min() <= 5:
                    break
            contact = int(distances.argmin()) if distances.min() <= 5 else -1
            cache[key] = contact, r[0], min(p[8] for p in path[:r[0]//50])
        return cache[key]

    with open(f"docs/{tag}-trials.csv", "w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow("start initial switch omit arm episode layout first intended chosen contact mn9 ms up correct".split())
        for start, initial, condition, omit, arm in product(range(10), (0, 1), range(3), (0, 1), arms):
            switch = (9, 11, 0)[condition]
            w = np.zeros(features.shape[-1])
            memory = test.Memory()
            for t in range(15):
                layout = (start+t)%2
                first = (start+t//2+condition)%2
                intended = initial ^ int(switch > 0 and t+1 >= switch)
                k = t%2, (start+t)%10
                obs = np.array([features[k][layout^o, o] for o in (first, 1-first)])
                if arm == "last":
                    idx, trace, _ = memory.choose(obs)
                else:
                    if drive is not None and arm == "accumulate":
                        scores = drive(k, layout, first, w)
                    else:
                        scores = obs @ w
                    idx = int(scores[1] > scores[0])
                chosen = first ^ idx
                contact, ms, up = walk(k, layout, chosen)
                sugar = contact == intended and not (omit and t == 4)
                mn9 = int(taste[int(sugar), (start+t)%5]) if contact >= 0 else -1
                if arm == "last" and contact >= 0:
                    memory.contact(trace, mn9)
                elif arm in ("accumulate", "zero"):
                    w = update(w, eligibility(obs, idx), mn9, .6 if arm == "accumulate" else 0)
                writer.writerow([start, initial, switch, omit, arm, t+1, layout, first, intended,
                                 chosen, contact, mn9, ms, up, int(contact == intended)])
    print("unique paths", len(cache), "prefixes", len(body.cache))


def report(tag="49zw"):
    import pandas as pd
    df = pd.read_csv(f"docs/{tag}-trials.csv")
    assert len(df) == (7200 if tag == "49zw" else 3600) and not df.duplicated(list(df.columns[:6])).any()
    assert (df.correct == (df.intended == df.contact)).all()
    assert ((df.mn9 >= 30) == (df.correct.astype(bool) & ~((df.omit == 1) & (df.episode == 5)))).all()
    rows = []
    for arm, x in df.groupby("arm"):
        rev = x[x.switch > 0]
        offset = rev.episode-rev.switch
        late = rev[offset >= 2]
        om = x[x.omit == 1].pivot(index=["start","initial","switch"], columns="episode", values="correct")
        rate = lambda z: z.correct.mean()
        rows.append(dict(arm=arm, acquisition=rate(x[x.episode.isin([3,4])]), after=om[6].mean(),
                         retained=om[om[5] == 1][6].mean(), normal=rate(x[(x.omit == 0)&(x.episode == 6)]),
                         switch=rate(rev[offset == 0]), next=rate(rev[offset == 1]),
                         recovery=rev[offset.between(0,2)].groupby(["start","initial","switch","omit"]).correct.max().mean(),
                         late=rate(late), minimum=late.groupby("initial").correct.mean().min(),
                         stable=rate(x[(x.switch == 0)&(x.episode >= 6)]), timeout=(x.contact < 0).sum(), up=x.up.min()))
    table = pd.DataFrame(rows).set_index("arm")
    print(table.round(4).to_string())
    table.to_csv(f"docs/{tag}-summary.csv")
    a = table.loc["accumulate"]
    print("pass", min(a.after,a.acquisition,a.late,a.recovery,a.stable) >= .85 and
          (tag != "49zw" or a.after-table.loc[["zero","last"],"after"].max() >= .4) and a.minimum >= .8 and
          a.late-table.loc["never","late"] >= .25 and a.up >= .8)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", action="store_true")
    report() if parser.parse_args().report else simulate()
