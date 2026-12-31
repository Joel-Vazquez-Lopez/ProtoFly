"""A90. Permit phase transfer only when resuming an existing walking bout."""
import sys
from sensory_phase import trace as requests, SEEDS, simulate


def trace(seed):
    d = requests(seed)
    previous = seen = False
    accept = []
    for r in d.itertuples():
        accept.append(bool(r.switch and r.walking and seen and not previous))
        previous = r.walking
        seen |= r.walking
    d["switch"] = accept
    return d


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    simulate(seed,"memory",90,trace(seed))
