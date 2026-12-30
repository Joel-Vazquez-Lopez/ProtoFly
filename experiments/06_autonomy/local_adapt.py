"""A45. Fixed symmetric adaptation on the six bilateral steering sources."""
from pathlib import Path
import sys
from recovery import simulate
from replication import SEEDS

if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for tag in ["a39","a42"]:
        if not Path(f"docs/phase2-a45-{tag}-{seed}-0.25.npz").exists():
            simulate(seed,[.25],tag,steering_gain=.05)
