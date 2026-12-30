"""A55. Neural recording to body commands without schedule access."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from irregular import BASE,SEEDS
from matched import FWD,TURN
from reversal_gate import Controller
from steering import simulate

RULES = ("original","sensory")


def path(seed,rule):
    return Path(f"results/phase2_a55-{seed}_paired_{rule}.csv")


def signals(seed,base=BASE,windows=140):
    with np.load(f"{base}{seed}.npz") as f:
        t,r = f["t"],f["root"]
        def counts(cell):
            return np.bincount(t[r==cell]//500,minlength=windows)
        x = sum(counts(FWD["DNg100"][s]) for s in ("left","right"))
        l,h = [counts(TURN["DNa02"][s]) for s in ("left","right")]
        left = np.bincount(f["left_ticks"]//500,minlength=windows)/int(f["nl"])
        right = np.bincount(f["right_ticks"]//500,minlength=windows)/(int(f["n"])-int(f["nl"]))
    return x,np.clip(.4*(l-h),-1,1),left,right


def trace(seed,rule):
    assert rule in RULES
    x,target,left,right = signals(seed)
    walking = x>=4
    for k in range(1,len(x)):
        walking[k] |= walking[k-1] and max(x[k-1],x[k])>=2
    gate = Controller("sensory")
    rows = [(0,False,0.,False,.1,0.)]
    for k,(active,v,l,r) in enumerate(zip(walking,target,left,right),1):
        if rule=="sensory":
            clear,tau,turn = gate.update(v,l,r)
        else:
            clear,tau,turn = False,.1,v+(rows[-1][-1]-v)*.999**500
        rows.append((k,active,v,clear,tau,turn))
    return pd.DataFrame(rows,columns="step walking target clear_turn turn_tau turn".split())


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for rule in RULES:
        if not path(seed,rule).exists():
            simulate(f"a55-{seed}",trace(seed,rule),{"paired_"+rule:1})
            print(seed,rule,"complete",flush=True)
