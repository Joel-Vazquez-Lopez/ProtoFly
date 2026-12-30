"""Reproduce A49 with complete A33 input capture."""
import sys
from pathlib import Path
from recovery import simulate
from replication import SEEDS

if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for tag in ("a39","a42"):
        if not Path(f"docs/phase2-a50-{tag}-{seed}.npz").exists():
            simulate(seed,[.25],tag,trace48=True,depress=True)
