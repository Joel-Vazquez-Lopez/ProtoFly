"""A91. Rewind independently at every eligible sensory request."""
from copy import deepcopy
import sys
import numpy as np
from noisy import schedule, SEEDS
from sensory_phase import trace
from handover import simulate, path


def targets(seed,i):
    strong = schedule(seed)[:-2]
    return [(j,j-k,a,z,side) for k,(lo,hi,*_) in enumerate(strong) if lo<=i<hi
            for j,(a,z,side,*_) in enumerate(strong) if k<=j<=k+2]


class Carryover:
    exp = 91

    def __init__(self,seed,d):
        self.seed = seed
        self.ends = {i:max([i+1]+[z for _,_,_,z,_ in targets(seed,i)])
                     for i in np.flatnonzero(d.switch.to_numpy()[1:])}
        self.initial = {}
        self.data = {}

    def record(self,i,arm,state,poses,up,control,sensor,v):
        z = self.ends[i]
        key = f"{i}_{arm}_"
        for k,x in zip(["integration","contacts","controller"],state):
            self.data[key+k] = x.copy()
        self.data[key+"poses"] = np.array(poses[i:z+1])
        self.data[key+"control"] = np.array(control[i:z])
        self.data[key+"up"] = np.array(up[i*50:z*50+1])
        self.data[key+"feet"] = sensor[i*50:z*50:50,:,1].copy()
        self.data[key+"velocity"] = np.array(v)
        if arm in ("native","continuous"):
            src = "81-memory" if arm=="native" else "88-body"
            with np.load(f"docs/phase2-a{src}.npz") as f:
                for k,s,t in [("poses",i,z+1),("control",i,z),("up",50*i-1,50*z)]:
                    np.testing.assert_allclose(self.data[key+k],f[f"{self.seed}_memory_{k}"][s:t],
                                               atol=1e-7,rtol=0)

    def branch(self,i,rows,offsets,gait,window,velocity,restore,poses,up,control,sensor):
        for arm in ["keep","return"]+(["continuous"] if i==min(self.ends) else []):
            state = restore()
            old = deepcopy(gait)
            shifted = False
            v = []
            for t in range(i,self.ends[i]):
                v.append(velocity())
                r = rows[t]
                switch = (r.switch if arm=="continuous" else
                          t==i or (arm=="return" and shifted and r.walking))
                if switch:
                    assert r.walking
                    old.offset,old.leg_offset = gait.offset,gait.leg_offset
                    shifted = not shifted
                    gait.offset,gait.leg_offset = tuple(x+np.pi for x in offsets) if shifted else offsets
                window(r,shifted,old if switch else None)
            self.record(i,arm,state,poses,up,control,sensor,v)

    def complete(self,poses,up,control,sensor,v):
        for i,z in self.ends.items():
            self.record(i,"native",self.initial[i],poses,up,control,sensor,v[i:z])
        np.savez_compressed(path(91,self.seed,"forks"),**self.data)
        print(self.seed,len(self.ends),"verified",flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    d = trace(seed)
    simulate(seed,"memory",91,d,probe=Carryover(seed,d))
