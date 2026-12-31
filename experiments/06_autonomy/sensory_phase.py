"""A88. Schedule a single smooth transfer on a confirmed change of side."""
import sys
import numpy as np
from burst import commands, signals, SEEDS, REF, WINDOWS
from handover import simulate


def trace(seed):
    d = commands(seed,"memory")
    _,_,left,right = signals(seed,REF,WINDOWS)
    recent = confirmed = pending = 0
    switches = [False]
    for l,r,walk in zip(left,right,d.walking.iloc[1:]):
        side = int(np.sign(l-r)) if l+r>=1 and abs(l-r)>=.4*(l+r) else 0
        if not side or side!=confirmed:
            pending = 0
        if side and side==recent and side!=confirmed:
            pending = 3 if confirmed else 0
            confirmed = side
        switch = bool(pending and walk)
        switches.append(switch)
        pending = 0 if switch else max(0,pending-1)
        recent = side
    d["switch"] = switches
    return d


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    simulate(seed,"memory",88,trace(seed))
