"""A75. A frozen comparison on independent full recurrent recordings."""
import sys
import numpy as np
from handover import path, simulate
from independent import SEEDS, BASE as INPUT, WINDOWS
from pooled_pause import commands as pooled
from ambiguity import commands as baseline

BASE = "docs/phase2-a75-"


def chosen():
    import pandas as pd
    results = pd.read_csv("docs/phase2-a72-histories.csv").query('mode=="guard"')
    assert len(results)==16
    return "guard" if results.upright.all() else "turn"


def commands(seed, mode):
    if mode=="original":
        return baseline(seed, INPUT, WINDOWS, suppress=False)
    assert mode==chosen()
    return pooled(seed, INPUT, WINDOWS)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in ["original",chosen()]:
        if not path(75,seed,mode).exists():
            simulate(seed,mode,75,commands(seed,mode))
