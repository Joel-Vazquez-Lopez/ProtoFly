"""A72. Test A71 walking plus selective steering interpolation."""
import sys
from handover import SEEDS, path, simulate
from pooled_pause import commands

MODES = ("pause", "guard")


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in MODES:
        if not path(72,seed,mode).exists():
            simulate(seed,mode,72,commands(seed))
