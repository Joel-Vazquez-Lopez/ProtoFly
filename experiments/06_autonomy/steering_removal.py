"""A104. Paired branches with the steering input to the gait set to zero."""
import sys
import numpy as np
from burst import commands, schedule, SEEDS
from handover import path, simulate, smooth

BASE = "docs/phase2-a104-"


class Removal:
    exp = 104

    def __init__(self,seed,experiment=104):
        self.exp = experiment
        self.fade = False
        self.seed = seed
        self.ends = {i:z for i,z,*_ in schedule(seed)[1:-2]}
        self.output = {}

    def setup(self,foot,gait,weight):
        # Record actual inputs at the gait boundary, independent of stored controls.
        step = gait.action_step
        self.sent = []

        def observe(dt,drive,turn):
            if self.fade:
                turn *= 1-smooth(min(1.,(len(self.sent)+1)/500))
            self.sent.append(turn)
            return step(dt,drive,turn)
        gait.action_step = observe

    def branch(self,i,end,rows,window,restore,poses,up,control,sensor):
        for arm in ("zero","original"):
            state = restore()
            if arm=="original":
                for label,x in zip(["integration","contacts","controller"],state):
                    self.output[f"{i}_{label}"] = x.copy()
            self.sent.clear()
            self.fade = self.exp==105 and arm=="zero"
            for r in rows[i:end]:
                window(r,zero_turn=self.exp==104 and arm=="zero")
            k = f"{i}_{arm}_"
            self.output[k+"poses"] = np.array(poses[i:end+1])
            self.output[k+"control"] = np.array(control[i:end])
            self.output[k+"up"] = np.array(up[i*50:end*50+1])
            self.output[k+"sent"] = np.array(self.sent)

    def finish(self,poses,up,control):
        with np.load("docs/phase2-a81-memory.npz") as f:
            for label,x in [("poses",poses),("up",up[1:]),("control",control)]:
                np.testing.assert_allclose(x,f[f"{self.seed}_memory_{label}"][:len(x)],atol=1e-7,rtol=0)
        np.savez_compressed(path(self.exp,self.seed,"removal"),**self.output)
        print(self.seed,len(self.ends),"verified",flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    simulate(seed,"memory",104,commands(seed,"memory"),probe=Removal(seed))
