"""A85. Fork complete MuJoCo data at the same reversal under both histories."""
import sys
import numpy as np
import pandas as pd
from burst import commands as memory
from extra_step import commands as extra
from handover import simulate, path


def panel():
    d = pd.read_csv("docs/phase2-a84-turns.csv").query('group=="opposite"')
    assert len(d)==43 and d.added.sum()==0
    return d


class Probe:
    def __init__(self,seed,source,exp=85):
        self.seed,self.source,self.exp = seed,source,exp
        h = panel().query("seed==@seed")
        self.ends = dict(zip(h.start,h.end))
        self.output = {}

    def record(self,i,arm,initial,poses,up,control,sensor,jumps):
        end = self.ends[i]
        assert len(poses)==end+1 and len(up)==end*50+1
        k = f"{i}_{arm}_"
        for name,value in zip(["state","contacts","controller"],initial):
            self.output[k+name] = value.copy()
        self.output[k+"poses"] = np.array(poses[i:])
        self.output[k+"up"] = np.array(up[50*i:])
        self.output[k+"control"] = np.array(control[i:])
        self.output[k+"ground"] = sensor[50*i:50*end,:,1].copy()
        self.output[k+"jump"] = np.array(jumps)

    def finish(self,poses,up,control):
        k = f"{self.seed}_memory_"
        with np.load(f"docs/phase2-a{self.source}-memory.npz") as f:
            for name,x in [("poses",poses),("up",up[1:]),("control",control)]:
                np.testing.assert_allclose(x,f[k+name][:len(x)],atol=1e-7,rtol=0)
        np.savez_compressed(path(self.exp,self.seed,self.source),**self.output)
        print(self.exp,self.seed,self.source,len(self.ends),flush=True)


def run(seed,exp=85):
    if seed not in panel().seed.values:
        return
    a,b = memory(seed,"memory"),extra(seed,"memory")
    for start,end in Probe(seed,81,exp).ends.items():
        cols = ["walking","target","turn","clear_turn"]
        pd.testing.assert_frame_equal(a[cols].iloc[start+1:end+1],b[cols].iloc[start+1:end+1])
    for source,d in [(81,a),(83,b)]:
        simulate(seed,"memory",exp,d,probe=Probe(seed,source,exp))


if __name__=="__main__":
    args = sys.argv[1:]
    exp = 86 if args[0]=='--86' else 85
    for seed in args[int(exp==86):]:
        run(int(seed),exp)
