"""A54. Each update uses only the completed sample and stored controller state."""
from pathlib import Path
import sys
import numpy as np
from gait_replay import commands,SEEDS
from steering import simulate

RULES = ("motor","sensory")


class Controller:
    def __init__(self,rule):
        assert rule in RULES
        self.rule = rule
        self.side = 0
        self.turn = 0.

    def update(self,target,left,right):
        clear = False
        tau = .1
        if self.rule=="motor":
            if target*self.turn<0:
                tau = .02
        elif left+right>=1 and abs(left-right)>=.4*(left+right):
            side = 1 if left>right else -1
            if side!=self.side:
                clear = True
                self.turn = 0.
                self.side = side
        self.turn = target+(self.turn-target)*(1-.0001/tau)**500
        return clear,tau,self.turn


def samples(tag,seed):
    with np.load(f"docs/phase2-a51-{tag}-{seed}-0.25.npz") as f:
        l,r = [np.bincount(f[side+"_ticks"]//500,minlength=140) for side in ("left","right")]
        np.testing.assert_array_equal(l+r,f["pooled"])
        return l/int(f["nl"]),r/(int(f["n"])-int(f["nl"]))


def trace(tag,seed,rule):
    d = commands(tag,seed,"original_gate")
    left,right = samples(tag,seed)
    gate = Controller(rule)
    rows = [(False,.1,0.)]+[gate.update(x,l,r) for x,l,r in zip(d.target.iloc[1:],left,right)]
    d["clear_turn"],d["turn_tau"],d["turn"] = zip(*rows)
    return d


def path(tag,seed,rule):
    return Path(f"results/phase2_a54-{tag}-{seed}_{rule}.csv")


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for tag in ("a39","a42"):
        for rule in RULES:
            if not path(tag,seed,rule).exists():
                simulate(f"a54-{tag}-{seed}",trace(tag,seed,rule),{rule:1})
                print(tag,seed,rule,"complete",flush=True)
