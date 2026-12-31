"""A93. Reciprocal instantaneous horizontal velocity swaps at later cue onsets."""
from copy import deepcopy
import sys
import numpy as np
import pandas as pd
from handover import simulate, path
from sensory_phase import trace, SEEDS

BASE = "docs/phase2-a93-"


def panel():
    d = pd.read_csv("docs/phase2-a91-turns.csv").query('eligible and arm=="return"')
    assert len(d)==168 and d.large.sum()==60
    return d.sort_values(["seed","request","start"])


class Momentum:
    exp = 93

    def __init__(self,seed):
        self.seed = seed
        self.cases = panel().query("seed==@seed")
        self.ends = self.cases.groupby("request").end.max().to_dict()
        self.output = {}

    def setup(self,foot,thorax):
        self.mj,self.model,self.data = foot.mj,foot.model,foot.data
        self.temp = self.mj.MjData(self.model)
        self.nested = self.mj.MjData(self.model)
        self.thorax = thorax
        root, = np.flatnonzero(self.model.jnt_type==self.mj.mjtJoint.mjJNT_FREE)
        assert self.model.body_rootid[thorax]==self.model.jnt_bodyid[root]
        start = self.model.jnt_dofadr[root]
        self.xy = slice(start,start+2)

    def motion(self):
        m,s = self.mj,self.temp
        m.mj_copyData(s,self.model,self.data)
        m.mj_forward(self.model,s)
        v = np.empty(6)
        m.mj_objectVelocity(self.model,s,m.mjtObj.mjOBJ_BODY,self.thorax,v,0)
        axis = s.xmat[self.thorax].reshape(3,3)[:2,0]
        c,h = axis/np.linalg.norm(axis)
        return np.r_[v,c,h,c*v[3]+h*v[4],-h*v[3]+c*v[4]]

    def intervene(self,key,donor=None):
        d = self.data
        v = self.motion()
        c,h = v[6:8]
        change = np.zeros_like(d.qvel)
        if donor is not None:
            change[self.xy] = np.array([[c,-h],[h,c]])@(donor[-2:]-v[-2:])
        pos,vel = d.qpos.copy(),d.qvel.copy()
        d.qvel[self.xy] = (vel+change)[self.xy]
        after = self.motion()
        np.testing.assert_array_equal(pos,d.qpos)
        np.testing.assert_array_equal(vel+change,d.qvel)
        np.testing.assert_allclose(after[[0,1,2,5,6,7]],v[[0,1,2,5,6,7]],rtol=0,atol=1e-8)
        np.testing.assert_allclose(after[-2:],(v if donor is None else donor)[-2:],rtol=0,atol=1e-8)
        self.output[key+"velocity"] = np.stack([v,after])
        self.output[key+"qvel"] = np.stack([vel,d.qvel])
        self.output[key+"xy"] = self.xy.start
        self.output[key+"qpos"] = pos
        return v

    def branch(self,i,rows,offsets,gait,window,checkpoint,restore,poses,up,control):
        cases = {r.start:r for r in self.cases.query("request==@i").itertuples()}
        # Each pass uses the same prefix. The third pass supplies the reciprocal
        # counterfactual once the returned donor velocities are known.
        donors = {}
        for history,swap in [("native",False),("return",True),("native",True)]:
            restore()
            shifted = False
            old = deepcopy(gait)
            for t in range(i,self.ends[i]):
                r = rows[t]
                if t not in cases:
                    switch = history=="return" and (t==i or (shifted and r.walking))
                    if switch:
                        old.offset,old.leg_offset = gait.offset,gait.leg_offset
                        shifted = not shifted
                        gait.offset,gait.leg_offset = tuple(x+np.pi for x in offsets) if shifted else offsets
                    window(r,shifted,old if switch else None)
                    continue
                assert not shifted
                case = cases[t]
                key = f"{i}_{t}_{history}_"
                initial,_,rewind = checkpoint(t,case.end,self.nested)
                if swap:
                    other = "native" if history=="return" else "return"
                    self.intervene(key+"swap_",donors[other,t])
                    for u in range(t,case.end):
                        window(rows[u])
                    self.record(key+"swap_",t,case.end,poses,up,control)
                rewind()
                if history=="native" and swap:
                    np.testing.assert_array_equal(self.motion(),donors[history,t])
                else:
                    donors[history,t] = self.intervene(key+"sham_")
                    for label,value in zip(["integration","contacts","controller"],initial):
                        self.output[key+label] = value.copy()
                # Advance exactly one window here. The next cue can also be a target.
                window(r)
                if history=="native" and swap and t==max(cases):
                    break
            if history=="native" and swap:
                continue
            with np.load("docs/phase2-a91-forks.npz") as f:
                k = f"{self.seed}_{i}_{history}_"
                for name,x in [("poses",poses[i:]),("control",control[i:]),("up",up[i*50:])]:
                    np.testing.assert_allclose(x,f[k+name][:len(x)],atol=1e-7,rtol=0)
            for t,case in cases.items():
                self.record(f"{i}_{t}_{history}_sham_",t,case.end,poses,up,control)

    def record(self,key,t,end,poses,up,control):
        for label,x in [("poses",poses[t:end+1]),("control",control[t:end]),("up",up[50*t:50*end+1])]:
            self.output[key+label] = np.array(x)

    def finish(self):
        for key,x in self.output.items():
            if "_swap_" in key and key.endswith(("poses","control","qpos")):
                y = self.output[key.replace("_swap_","_sham_")]
                if key.endswith("poses"):
                    np.testing.assert_array_equal(x[0],y[0])
                    np.testing.assert_array_equal(x[:,1],y[:,1])
                elif key.endswith("control"):
                    np.testing.assert_array_equal(x[:,[0,1,3]],y[:,[0,1,3]])
                else:
                    np.testing.assert_array_equal(x,y)
        np.savez_compressed(path(self.exp,self.seed,"momentum"),**self.output)
        print(self.seed,len(self.cases),"verified",flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    simulate(seed,"memory",93,trace(seed),probe=Momentum(seed))
