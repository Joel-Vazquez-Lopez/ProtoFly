"""A56. Movement timing controls with unchanged A54 steering."""
from pathlib import Path
import sys
import pandas as pd
from irregular_body import signals,trace,SEEDS
from steering import simulate

BASE = "docs/phase2-a56-"


def misses():
    d = pd.read_csv("docs/phase2-a55-epochs.csv")
    m = d[(d.rule=="sensory")&(d.kind=="reversal")&~d.correct]
    assert len(m)==5
    return m


def sustained(x):
    moving = False
    last = 0
    for value in x:
        if value>=4 or min(value,last)>=2:
            moving = True
        elif max(value,last)<2:
            moving = False
        yield moving
        last = value


def variants(seed):
    d = trace(seed,"sensory")
    alt = d.copy()
    alt["walking"] = [False,*sustained(signals(seed)[0])]
    yield "sustained",alt
    for row in misses().itertuples():
        if row.seed==seed:
            control = d.iloc[:row.end+1].copy()
            control.loc[row.start+1:,"walking"] = True
            yield f"force{row.start}",control


def path(seed,name):
    return Path(f"results/phase2_a56-{seed}_{name}.csv")


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for name,d in variants(seed):
        if not path(seed,name).exists():
            simulate(f"a56-{seed}",d,{name:1})
            print(seed,name,"complete",flush=True)
