"""A98. Paired front-leg inputs on the unmodified A81 trajectory."""
import sys
import numpy as np
from noisy import SEEDS, schedule
from burst import commands
from handover import simulate, path

BASE = "docs/phase2-a98-"
ARMS = ("lf_plus","lf_minus","rf_plus","rf_minus","sham")


class FrontPulse:
    exp = 98

    def __init__(self,seed):
        self.seed = seed
        self.ends = {i:z for i,z,*_ in schedule(seed)[1:-2]}
        self.output = {}

    def setup(self,foot,gait,weight):
        from protofly.agents.nmf_gait import _joint_key, JOINTS
        self.output["weight"] = weight
        self.pulses = {}
        u = np.sin(np.pi*np.arange(1,501)/500)**2
        u[-1] = 0.
        for leg in ("lf","rf"):
            lookup = {_joint_key(d.name)[1]:i for i,d in enumerate(gait.order) if _joint_key(d.name)[0]==leg}
            ix = np.array([lookup[name] for name in JOINTS])
            v = np.zeros_like(gait.stride)
            v[ix] = .02*gait.stride[ix]/np.linalg.norm(gait.stride[ix])
            self.output[leg+"_index"] = ix
            self.output[leg+"_peak"] = v[ix]
            self.pulses[leg+"_plus"] = u[:,None]*v
            self.pulses[leg+"_minus"] = -self.pulses[leg+"_plus"]
        mirror = [-1 if j.endswith(("yaw","roll")) else 1 for j in JOINTS]
        np.testing.assert_allclose(self.output["lf_peak"]*mirror,self.output["rf_peak"],atol=1e-12)
        self.pulses["sham"] = np.zeros_like(self.pulses["lf_plus"])

    def branch(self,i,end,rows,window,restore,poses,up,control,sensor):
        t = next((j for j in range(i,end) if rows[j].walking),-1)
        self.output[f"{i}_onset"] = t
        for arm in ARMS:
            state = restore()
            if arm=="sham":
                for label,x in zip(["integration","contacts","controller"],state):
                    self.output[f"{i}_{label}"] = x.copy()
            for j in range(i,end):
                window(rows[j],pulse=self.pulses[arm] if j==t else None)
            k = f"{i}_{arm}_"
            self.output[k+"poses"] = np.array(poses[i:end+1])
            self.output[k+"control"] = np.array(control[i:end])
            self.output[k+"up"] = np.array(up[i*50:end*50+1])
            self.output[k+"feet"] = sensor[i*50:end*50,:,1:4].copy()

    def finish(self,poses,up,control):
        with np.load("docs/phase2-a81-memory.npz") as f:
            for label,x in [("poses",poses),("up",up[1:]),("control",control)]:
                np.testing.assert_allclose(x,f[f"{self.seed}_memory_{label}"][:len(x)],atol=1e-7,rtol=0)
        np.savez_compressed(path(98,self.seed,"front"),**self.output)
        print(self.seed,len(self.ends),"verified",flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    simulate(seed,"memory",98,commands(seed,"memory"),probe=FrontPulse(seed))
