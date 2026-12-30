"""A53. Intervene only after the archived prefix of each right cue."""
from pathlib import Path
import sys
import numpy as np
from gait_replay import commands,SEEDS
from steering import simulate

MISSES = {("a39",639003),("a42",639001),("a42",639002),("a42",639006)}


def onset(tag,seed):
    return 40 if (seed%2==1)==(tag=="a39") else 30


def modes(tag,seed):
    return ["reset","bypass"]+(["neutral","full"] if (tag,seed) in MISSES else [])


def path(tag,seed,mode):
    return Path(f"results/phase2_a53-{tag}-{seed}_{mode}.csv")


def trace(tag,seed,mode):
    start = onset(tag,seed)
    d = commands(tag,seed,"original_gate").iloc[:start+11].copy()
    if mode=="reset":
        state = 0.
        for i in range(start+1,start+11):
            target = d.at[i,"target"]
            state = target+(state-target)*.999**500
            d.at[i,"turn"] = state
    else:
        if mode in ("full","neutral"):
            d.loc[start+1:,"target"] = -1. if mode=="full" else 0.
        d.loc[start+1:,"turn"] = d.loc[start+1:,"target"]
    return d


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for tag in ("a39","a42"):
        for mode in modes(tag,seed):
            if path(tag,seed,mode).exists():
                continue
            k = onset(tag,seed)+1
            simulate(f"a53-{tag}-{seed}",trace(tag,seed,mode),{mode:1},
                     reset_step=k if mode=="reset" else None,
                     bypass_step=None if mode=="reset" else k)
            print(tag,seed,mode,"complete",flush=True)
