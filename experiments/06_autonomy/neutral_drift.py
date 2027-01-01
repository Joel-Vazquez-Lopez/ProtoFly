"""A106. Zero steering from warmup with matched pauses or sustained walking."""
import sys
import numpy as np
from burst import commands, SEEDS, schedule
from handover import path, simulate

BASE = "docs/phase2-a106-"


def runs(seed):
    yield "matched"
    if seed==657001:
        yield "continuous"
    if seed==657002:
        yield "opposite"


class Monitor:
    def __init__(self,seed,mode):
        self.seed,self.mode = seed,mode
        self.counts = []
        self.ticks = 0
        self.peak = 0.

    def setup(self,gait):
        step = gait.action_step
        self.offset = gait.leg_offset.copy()
        self.joints = gait.offset.copy()

        def observed(dt,drive,turn):
            assert turn==0 and drive==1
            self.ticks += 1
            self.peak = max(self.peak,abs(turn))
            return step(dt,drive,turn)
        gait.action_step = observed

    def sample(self):
        self.counts.append(self.ticks)
        self.ticks = 0

    def finish(self,poses,up,control,events):
        np.testing.assert_array_equal(self.counts,np.array(control)[:,3]*500)
        np.savez_compressed(path(106,self.seed,self.mode),poses=poses,up=up,control=control,
                            events=events,counts=self.counts,peak=self.peak,
                            offsets=self.offset,joints=self.joints)
        print(self.seed,self.mode,"recorded",flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in runs(seed):
        d = commands(seed,"memory")
        d["target"] = 0.
        d["clear_turn"] = False
        if mode!="matched":
            d.loc[d.index[1:],"walking"] = True
        simulate(seed,mode,106,d,probe=Monitor(seed,mode))
