"""A105. Fade the original steering over 50 ms of walking."""
import sys
from steering_removal import Removal, commands, simulate, SEEDS

if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    simulate(seed,"memory",105,commands(seed,"memory"),probe=Removal(seed,105))
