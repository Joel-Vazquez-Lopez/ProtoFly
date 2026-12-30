"""A52. Body-only replay of matched A51 motor streams."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from matched import FWD,TURN
from steering import simulate

MODES = ("original_gate","memoryless")
SEEDS = range(639001,639009)


def commands(tag,seed,mode):
    assert mode in MODES
    with np.load(f"docs/phase2-a51-{tag}-{seed}-0.25.npz") as f:
        t,r = f["t"],f["root"]
    def count(root):
        return np.bincount(t[r==root]//500,minlength=140)
    x = sum(count(FWD["DNg100"][s]) for s in ("left","right"))
    l,h = [count(TURN["DNa02"][s]) for s in ("left","right")]
    target = np.clip(.4*(l-h),-1,1)
    active = x>=4
    if mode=="original_gate":
        for k in range(1,len(x)):
            active[k] |= active[k-1] and max(x[k-1],x[k])>=2
    retain = (1-.0001/.1)**500
    turn = [0.]
    for v in target:
        turn.append(v+(turn[-1]-v)*retain)
    return pd.DataFrame(dict(step=np.arange(141),forward=np.r_[0,x],walking=np.r_[False,active],
                             target=np.r_[0.,target],turn=turn))


def path(tag,seed,mode):
    return Path(f"results/phase2_a52-{tag}-{seed}_{mode}.csv")


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for tag in ("a39","a42"):
        for mode in MODES:
            if not path(tag,seed,mode).exists():
                simulate(f"a52-{tag}-{seed}",commands(tag,seed,mode),{mode:1})
                print(tag,seed,mode,"complete",flush=True)
