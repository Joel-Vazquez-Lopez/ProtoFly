"""A107. Cross steering history with the final 50 ms of gait steering."""
import sys
import numpy as np
from burst import SEEDS, commands, schedule
from handover import simulate, path, smooth

BASE = "docs/phase2-a107-"
ARMS = {"N":("NF","NFsoft","N0"),"H":("H0soft","original")}


class Cross:
    exp = 107

    def __init__(self,seed,history):
        self.seed,self.history = seed,history
        self.ends = {i:z for i,z,*_ in schedule(seed)[1:-2]}
        self.output = {}
        self.arm = "original"
        self.sent = []
        with np.load("docs/phase2-a105-body.npz") as f:
            self.fade = {i:f[f"{seed}_{i}_zero_sent"] for i in self.ends}

    def setup(self,foot,gait,weight):
        step = gait.action_step

        def observe(dt,drive,turn):
            k = len(self.sent)
            if self.arm in ("NF","NFsoft","H0soft"):
                turn = self.wave[k]
                u = smooth(min(1.,(k+1)/100))
                if self.arm=="NFsoft":
                    turn *= u
                if self.arm=="H0soft":
                    turn *= 1-u
            self.sent.append(turn)
            return step(dt,drive,turn)
        gait.action_step = observe

    def branch(self,i,end,rows,window,restore,poses,up,control,sensor):
        self.wave = self.fade[i]
        for arm in ARMS[self.history]:
            state = restore()
            if arm==ARMS[self.history][0]:
                for label,x in zip(("integration","contacts","controller"),state):
                    self.output[f"{i}_{self.history}_{label}"] = x.copy()
            self.arm = arm
            self.sent.clear()
            for r in rows[i:end]:
                window(r)
            prefix = f"{i}_{arm}_"
            self.output[prefix+"sent"] = np.asarray(self.sent)
            self.output[prefix+"poses"] = np.array(poses[i:end+1])
            self.output[prefix+"control"] = np.array(control[i:end])
            self.output[prefix+"up"] = np.array(up[i*50:end*50+1])

    def finish(self,poses,up,control):
        neutral = self.history=="N"
        archive = "106" if neutral else "81"
        mode = "matched" if neutral else "memory"
        with np.load(f"docs/phase2-a{archive}-body.npz" if neutral else "docs/phase2-a81-memory.npz") as f:
            for label,x in [("poses",poses),("up",up if neutral else up[1:]),("control",control)]:
                np.testing.assert_allclose(x,f[f"{self.seed}_{mode}_{label}"][:len(x)],atol=1e-7,rtol=0)
        np.savez_compressed(path(107,self.seed,self.history),**self.output)
        print(self.seed,self.history,"verified",flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for history in ARMS:
        d = commands(seed,"memory")
        if history=="N":
            d["target"] = 0.
            d["clear_turn"] = False
        simulate(seed,"memory",107,d,probe=Cross(seed,history))
