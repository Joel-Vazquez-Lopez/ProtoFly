"""A57. Identical A54 steering with A55 and A56 walking on each fresh recording."""
from pathlib import Path
import sys
import pandas as pd
from noisy import SEEDS,BASE,WINDOWS
from coordination import sustained
from irregular_body import signals
from reversal_gate import Controller
from steering import simulate

RULES = ("a55","a56")


def path(seed,rule):
    return Path(f"results/phase2_a57-{seed}_{rule}.csv")


def trace(seed,rule):
    assert rule in RULES
    x,target,left,right = signals(seed,BASE,WINDOWS)
    walking = x>=4
    if rule=="a55":
        for k in range(1,len(x)):
            walking[k] |= walking[k-1] and max(x[k-1],x[k])>=2
    else:
        walking = list(sustained(x))
    gate = Controller("sensory")
    rows = [(0,False,0.,False,.1,0.)]
    for k,(active,v,l,r) in enumerate(zip(walking,target,left,right),1):
        rows.append((k,active,v,*gate.update(v,l,r)))
    return pd.DataFrame(rows,columns="step walking target clear_turn turn_tau turn".split())


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for rule in RULES:
        if not path(seed,rule).exists():
            simulate(f"a57-{seed}",trace(seed,rule),{rule:1})
            print(seed,rule,"complete",flush=True)
