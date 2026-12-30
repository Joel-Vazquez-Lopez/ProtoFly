"""A55. Independent schedules, initialization and antennal event streams."""
from pathlib import Path
import sys
import numpy as np

SEEDS = range(655001,655017)
BASE = "docs/phase2-a55-"


def streams(seed):
    assert seed in SEEDS
    return [np.random.default_rng(s) for s in np.random.SeedSequence(seed).spawn(3)]


def schedule(seed):
    rng = streams(seed)[0]
    k = int(rng.integers(20,28))
    side = int(rng.choice([-1,1]))
    rows = []
    for _ in range(rng.integers(3,5)):
        end = k+int(rng.integers(8,13))
        high = int(rng.choice([90,100,110]))
        rows.append((k,end,side,high,120-high))
        k,side = end,-side
    k += int(rng.integers(3,7))
    side = int(rng.choice([-1,1]))
    return rows+[(k,k+10,side,60,40),(k+10,k+20,-side,60,40)]


def generate(seed,n,nl):
    _,drive,antenna = streams(seed)
    t,i = np.where(drive.random((5000,15))<.005)
    times,ids = [t],[i]
    for start,end,side,high,low in schedule(seed):
        rates = np.where((np.arange(n)<nl)==(side==1),high,low)
        tick,cell = np.where(antenna.random(((end-start)*500,n))<rates/10000)
        assert side*((cell<nl).sum()/nl-(cell>=nl).sum()/(n-nl))>0
        times.append(start*500+tick)
        ids.append(cell+15)
    return np.concatenate(times),np.concatenate(ids)


if __name__=="__main__":
    from recovery import simulate
    seed = int(sys.argv[1])
    assert seed in SEEDS
    if not Path(f"{BASE}{seed}.npz").exists():
        simulate(seed,[.25],"a39",bilateral=True,irregular=True)
