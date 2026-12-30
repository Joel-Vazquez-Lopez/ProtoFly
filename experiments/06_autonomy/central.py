"""A41. Central-only adaptation against the same A39 histories."""
import sys
from recovery import simulate
from replication import SEEDS

if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    simulate(seed,[.25],"a41")
