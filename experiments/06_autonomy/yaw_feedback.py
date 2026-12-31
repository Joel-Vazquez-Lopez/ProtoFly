"""A80 bounded gait feedback from the previous 100 ms of measured rotation."""
import sys
import math
from handover import SEEDS, path, simulate, smooth
from pooled_pause import commands

MODES = ("boost", "feedback")


def decide(mode, row, turn, poses, controls):
    eligible = (row.walking and len(controls)>=2 and controls[-1][3] and controls[-2][3]
                and not row.clear_turn and abs(turn)>=.1)
    if eligible:
        dy = math.remainder(poses[-1][5]-poses[-3][5], 2*math.pi)
        active = mode=="boost" or dy*turn<=0
    else:
        active = False

    def send(j,x):
        if not active or turn*x<=0:
            return x
        envelope = smooth(min(1.,(j+1)/100,(499-j)/100))
        return x+envelope*x*(1-abs(x))
    return send


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in MODES:
        if not path(80,seed,mode).exists():
            simulate(seed,mode,80,commands(seed),decide)
