"""A74. Independent A57-like inputs and full recurrent recordings."""
import sys
from pathlib import Path
import numpy as np
from noisy import schedule, generate, rates, WINDOWS

BASE = "docs/phase2-a74-"
SEEDS = range(674001,674017)


def verify(seed):
    with np.load(f"{BASE}{seed}.npz") as f:
        np.testing.assert_array_equal(f["schedule"],schedule(seed))
        np.testing.assert_array_equal(f["hz"],rates(seed))
        n,nl = int(f["n"]),int(f["nl"])
        tick,stream = generate(seed,n,nl)
        np.testing.assert_array_equal(f["applied"], np.bincount(tick//500,minlength=WINDOWS))
        assert f["scope"]==3395 and f["weights"].shape==(WINDOWS,4)
        assert f["initial"].shape==(4,) and (f["initial"]<0).all()
        assert 0<nl<n and f["t"].shape==f["root"].shape and f["t"].max()<WINDOWS*500
        np.testing.assert_array_equal(f["pooled"], np.bincount(np.r_[f["left_ticks"],f["right_ticks"]]//500,minlength=WINDOWS))
        assert not f["hz"][-20:].any()


if __name__=="__main__":
    from recovery import simulate
    seed = int(sys.argv[1])
    assert seed in SEEDS and len({tuple(schedule(s)) for s in SEEDS})==16
    if not Path(f"{BASE}{seed}.npz").exists():
        simulate(seed,[.25],"a39",bilateral=True,irregular=True,noisy=True,noisy_output=BASE)
    verify(seed)
    print(seed, "verified", flush=True)
