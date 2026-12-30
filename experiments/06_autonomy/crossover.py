"""A42. Opposite cue sequence on the original histories."""
import sys
from recovery import simulate
from replication import SEEDS

if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    simulate(seed,[.25],"a42")
