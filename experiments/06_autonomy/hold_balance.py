"""A109. Factorial post-transition hold and swing correction interventions."""
import sys
import numpy as np
from burst import SEEDS, commands, schedule
from handover import path, simulate, smooth
from motion_cross import Motion

BASE = "docs/phase2-a109-"
ARMS = ("native","retarget","suppress","both")


def envelope(tick,length):
    return smooth(min(1.,(tick+1)/50,(length-1-tick)/50))


class HoldBalance(Motion):
    exp = 109

    def __init__(self,seed,history,output):
        super().__init__(seed,history,{},output)
        self.monitor = False

    def setup(self,foot,gait,weight):
        super().setup(foot,gait,weight)
        joints = self.m.dof_jntid[foot.dofs]
        self.idx = self.m.jnt_qposadr[joints]
        assert len(np.unique(self.idx))==42 and (self.m.jnt_type[joints]==self.mj.mjtJoint.mjJNT_HINGE).all()
        self.out["indices"] = self.idx.copy()

    def balance(self,gain,offset):
        if self.arm in ("suppress","both"):
            return 0.
        if gain and np.any(offset):
            self.count += 1
            self.max_offset = max(self.max_offset,gain*np.max(np.abs(offset)))
        return gain

    def target(self,j,angles,last,walking):
        if not walking:
            if self.elapsed==0:
                self.saved = last.copy()
                self.measured = self.d.qpos[self.idx].copy()
                self.holds.append(np.stack([self.saved,self.measured]))
            if self.arm in ("retarget","both"):
                u = envelope(self.elapsed,self.duration)
                angles = self.saved+u*(self.measured-self.saved)
                if self.elapsed==49:
                    np.testing.assert_allclose(angles,self.measured,atol=1e-12,rtol=0)
                if self.elapsed==self.duration-1:
                    np.testing.assert_array_equal(angles,self.saved)
            self.elapsed += 1
        self.jump = max(self.jump,np.max(np.abs(angles-last)))
        return angles

    def snapshot(self):
        kind = self.mj.mjtState.mjSTATE_INTEGRATION
        x = np.empty(self.mj.mj_stateSize(self.m,kind))
        self.mj.mj_getState(self.m,self.d,x,kind)
        return x

    def branch(self,i,end,rows,window,restore,poses,up,control,sensor):
        active = [k for k in range(i,end) if rows[k].walking]
        start = active[0]+1 if len(active)>=2 else end
        wave = self.waves[i] if self.history=="H" else np.zeros(len(active)*500)
        paused = any(not r.walking for r in rows[start:end])
        base = f"{i}_{self.history}_"
        for arm in ARMS:
            if arm!="native" and start==end:
                continue
            if not paused and arm in ("retarget","both"):
                continue
            restore()
            self.wave,self.index,self.sent = wave,0,[]
            for r in rows[i:start]:
                window(r)
            if arm=="native":
                self.out[base+"state"] = self.snapshot()
            else:
                np.testing.assert_array_equal(self.snapshot(),self.out[base+"state"])
            self.monitor = True
            self.arm = arm
            self.jump,self.count,self.max_offset = 0.,0,0.
            self.holds = []
            for k in range(start,end):
                if not rows[k].walking and (k==start or rows[k-1].walking):
                    stop = next((t for t in range(k,end) if rows[t].walking),end)
                    self.duration,self.elapsed = 500*(stop-k),0
                window(rows[k])
            self.monitor = False
            np.testing.assert_array_equal(self.sent,wave)
            key = base+arm+"_"
            self.out[key+"poses"] = np.asarray(poses[i:end+1])
            self.out[key+"control"] = np.asarray(control[i:end])
            self.out[key+"up"] = np.asarray(up[i*50:end*50+1])
            self.out[key+"sent"] = np.asarray(self.sent)
            self.out[key+"holds"] = np.asarray(self.holds).reshape(-1,2,42)
            self.out[key+"metrics"] = np.array([self.jump,self.count,self.max_offset])
        self.wave = None
        restore()
        for r in rows[i:end]:
            window(r)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    output = {}
    for history in ("N","H"):
        d = commands(seed,"memory")
        if history=="N":
            d["target"] = 0.
            d["clear_turn"] = False
        simulate(seed,"memory",109,d,probe=HoldBalance(seed,history,output))
    np.savez_compressed(path(109,seed,"hold"),**output)
