"""A57. Fresh randomized odour schedules and independent per-side rate noise."""
from pathlib import Path
import sys
import numpy as np

SEEDS = range(657001,657017)
BASE = "docs/phase2-a57-"
WINDOWS = 240


def streams(seed):
    assert seed in SEEDS or seed in range(674001,674017)
    return [np.random.default_rng(s) for s in np.random.SeedSequence(seed).spawn(4)]


def schedule(seed):
    rng = streams(seed)[0]
    k = int(rng.integers(24,32))
    side = int(rng.choice([-1,1]))
    rows = []
    for _ in range(rng.integers(8,12)):
        end = k+int(rng.integers(7,14))
        high = int(rng.choice([90,100,110]))
        rows.append((k,end,side,high,120-high))
        k,side = end,-side
    k += int(rng.integers(3,8))
    side = int(rng.choice([-1,1]))
    return rows+[(k,k+10,side,60,40),(k+10,k+20,-side,60,40)]


def rates(seed):
    rng = streams(seed)[2]
    hz = np.zeros((WINDOWS,2))
    for i,j,side,h,l in schedule(seed):
        nominal = [h,l] if side==1 else [l,h]
        hz[i:j] = np.clip(nominal+rng.normal(0,12,(j-i,2)),0,150)
    return hz


def generate(seed,n,nl):
    _,drive,_,antenna = streams(seed)
    t,i = np.where(drive.random((5000,15))<.005)
    times,ids = [t],[i]
    for k,(left,right) in enumerate(rates(seed)):
        if left+right:
            p = np.repeat([left,right],[nl,n-nl])/10000
            tick,cell = np.where(antenna.random((500,n))<p)
            times.append(k*500+tick)
            ids.append(cell+15)
    return np.concatenate(times),np.concatenate(ids)


if __name__=="__main__":
    from recovery import simulate
    seed = int(sys.argv[1])
    assert seed in SEEDS
    if not Path(f"{BASE}{seed}.npz").exists():
        simulate(seed,[.25],"a39",bilateral=True,irregular=True,noisy=True)
