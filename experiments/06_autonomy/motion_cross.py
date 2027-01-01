"""A108. Reciprocal whole-velocity swaps without changing body configuration."""
import sys
import numpy as np
from burst import SEEDS, commands, schedule
from handover import path, simulate

BASE = "docs/phase2-a108-"
TIMES = ("early","late")


def rotate(v,angle):
    result = v.copy()
    c,s = np.cos(angle),np.sin(angle)
    result[:2] = np.array([[c,-s],[s,c]])@v[:2]
    return result


class Motion:
    exp = 108

    def __init__(self,seed,history,donors,output):
        self.seed,self.history = seed,history
        self.donors,self.out = donors,output
        self.ends = {i:z for i,z,*_ in schedule(seed)[1:-2]}
        self.record = False
        self.wave = None
        self.index = 0
        self.wrench = np.zeros(6)
        self.waves = {}
        if history=="H":
            with np.load("docs/phase2-a107-body.npz") as f:
                self.waves = {i:f[f"{seed}_{i}_H0soft_sent"] for i in self.ends}

    def setup(self,foot,gait,weight):
        self.mj,self.m,self.d = foot.mj,foot.model,foot.data
        self.ground,self.weight,self.gait = foot.contacts.ground,weight,gait
        free, = np.flatnonzero(self.m.jnt_type==self.mj.mjtJoint.mjJNT_FREE)
        assert self.m.jnt_dofadr[free]==0 and self.m.jnt_qposadr[free]==0
        step = gait.action_step

        def observe(dt,drive,turn):
            if self.wave is not None:
                turn = self.wave[self.index]
                self.index += 1
                self.sent.append(turn)
            return step(dt,drive,turn)
        gait.action_step = observe

    def force(self):
        if not self.record:
            return
        total = 0.
        for k,c in enumerate(self.d.contact):
            if c.exclude or c.efc_address<0:
                continue
            if int(c.geom1) in self.ground or int(c.geom2) in self.ground:
                self.mj.mj_contactForce(self.m,self.d,k,self.wrench)
                total += np.linalg.norm(self.wrench[:3])
        self.forces.append(total/self.weight)

    def motion(self):
        matrix = np.empty(9)
        self.mj.mju_quat2Mat(matrix,self.d.qpos[3:7])
        return (self.d.qpos.copy(),self.d.qvel.copy(),np.arctan2(matrix[3],matrix[0]),self.gait.tau)

    def exchange(self,i,timing):
        history = self.history
        other = "N" if history=="H" else "H"
        q,v,yaw,tau = self.motion()
        _,dv,dyaw,dtau = self.donors[other,i,timing]
        np.testing.assert_allclose(tau,dtau,atol=1e-10,rtol=0)
        expected = rotate(dv,yaw-dyaw)
        self.d.qvel[:] = expected
        np.testing.assert_array_equal(q,self.d.qpos)
        np.testing.assert_array_equal(expected,self.d.qvel)
        np.testing.assert_allclose(rotate(self.d.qvel,dyaw-yaw),dv,atol=1e-7,rtol=0)
        self.out[f"{i}_{history}_{timing}_velocity"] = np.stack([v,self.d.qvel.copy()])
        self.out[f"{i}_{history}_{timing}_position"] = q
        self.out[f"{i}_{history}_{timing}_frame"] = np.array([yaw,tau])

    def branch(self,i,end,rows,window,restore,poses,up,control,sensor):
        active = [k for k in range(i,end) if rows[k].walking]
        eligible = len(active)>=2
        times = {i:"early",active[0]+1:"late"} if eligible else {}
        if self.history=="collect":
            for k in range(i,end):
                if k in times:
                    self.donors["N",i,times[k]] = self.motion()
                window(rows[k])
            return
        h = self.history
        for arm in (("sham",*TIMES) if eligible else ("sham",)):
            restore()
            self.wave = self.waves[i] if h=="H" else np.zeros(len(active)*500)
            self.index,self.sent = 0,[]
            key = f"{i}_{h}_{arm}_"
            for k in range(i,end):
                self.record = False
                if k in times:
                    timing = times[k]
                    if arm=="sham":
                        state = self.motion()
                        if h=="H":
                            self.donors[h,i,timing] = state
                        else:
                            for x,y in zip(state,self.donors[h,i,timing]):
                                np.testing.assert_array_equal(x,y)
                    if timing==arm:
                        self.exchange(i,timing)
                    self.record = arm in ("sham",timing)
                    self.forces = []
                window(rows[k])
                if self.record:
                    assert len(self.forces)==50
                    self.out[key+times[k]+"_force"] = np.array(self.forces)
            self.record = False
            np.testing.assert_array_equal(self.sent,self.wave)
            self.out[key+"sent"] = np.asarray(self.sent)
            self.out[key+"poses"] = np.asarray(poses[i:end+1])
            self.out[key+"control"] = np.asarray(control[i:end])
            self.out[key+"up"] = np.asarray(up[i*50:end*50+1])
        self.wave = None
        if eligible or h=="H":
            restore()
            for r in rows[i:end]:
                window(r)

    def finish(self,poses,up,control):
        neutral = self.history!="H"
        filename = "106-body" if neutral else "81-memory"
        mode = "matched" if neutral else "memory"
        with np.load(f"docs/phase2-a{filename}.npz") as f:
            for label,x in [("poses",poses),("up",up if neutral else up[1:]),("control",control)]:
                np.testing.assert_allclose(x,f[f"{self.seed}_{mode}_{label}"][:len(x)],atol=1e-7,rtol=0)
        print(self.seed,self.history,"verified",flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    donors,output = {},{}
    for history in ("collect","H","N"):
        d = commands(seed,"memory")
        if history!="H":
            d["target"] = 0.
            d["clear_turn"] = False
        simulate(seed,"memory",108,d,probe=Motion(seed,history,donors,output))
    np.savez_compressed(path(108,seed,"motion"),**output)
