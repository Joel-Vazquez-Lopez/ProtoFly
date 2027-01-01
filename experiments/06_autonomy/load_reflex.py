"""A114. Local sideways compliance based on the previous millisecond."""
import sys
import numpy as np
from front_placement import Placement, commands, simulate, path, SEEDS, solve
from leg_asymmetry import Trace

BASE = "docs/phase2-a114-"
ARMS = {"yield":1,"reverse":-1,"sham":0}


def request(force,contact,sign):
    return sign*.03*np.clip(force/.30,-1.,1.) if contact else 0.


class Reflex(Placement):
    exp = 114
    arms = ARMS

    def setup(self,foot,gait,weight):
        super().setup(foot,gait,weight)
        self.legs = [0,3]
        self.ix = np.array([foot.indices[k] for k in self.legs])
        step = gait.action_step
        def log(dt,drive,turn):
            if self.record and self.wave is None:
                self.sent.append(turn)
            return step(dt,drive,turn)
        gait.action_step = log

    def forces(self,ms):
        row = self.trace[ms-1]
        return [self.sign[leg]*row[leg,13]/(10*self.weight) for leg in self.legs]

    def adjust(self,angles,j):
        if not self.direction:
            return angles
        if j%10==0:
            ms = self.tick//10
            goal = np.zeros_like(self.offset)
            if ms and self.walk[ms-1]:
                row = self.trace[ms-1]
                c,s = self.d.xmat[self.th,[0,3]]
                axis = np.array([-s,c,0])/np.hypot(c,s)
                forces = self.forces(ms)
                for k,leg in enumerate(self.legs):
                    force = forces[k]
                    x = request(force,row[leg,11],self.direction)
                    self.log[ms,k] = x
                    if x:
                        self.mj.mj_jacBody(self.m,self.d,self.foot.jac,None,self.tip[leg])
                        goal[k] = solve(self.foot.jac[:,self.foot.dofs[self.ix[k]]],axis*x)
            self.delta = .01*(goal-self.offset)
        self.offset += self.delta
        assert np.max(abs(self.offset))<=.040000001
        self.peak = max(self.peak,np.max(abs(self.delta)))
        result = angles.copy()
        result[self.ix] += self.offset
        return result

    def read(self):
        Trace.read(self)

    def branch(self,i,end,rows,window,restore,poses,up,control,sensor):
        active = [k for k in range(i,end) if rows[k].walking]
        for h in (("H","S") if self.history=="H" else ("N",)):
            start = i if h=="S" else (active[0]+1 if len(active)>=2 else end)
            for arm,self.direction in self.arms.items():
                self.arm = arm
                if start==end and self.direction:
                    continue
                restore()
                self.wave = None if h=="S" else (self.waves[i] if h=="H" else np.zeros(len(active)*500))
                self.index,self.sent = 0,[]
                for r in rows[i:start]:
                    window(r)
                if arm==next(iter(self.arms)):
                    initial = self.snapshot()
                elif start<end:
                    np.testing.assert_array_equal(initial,self.snapshot())
                self.walk = np.repeat([r.walking for r in rows[start:end]],50)
                self.tick,self.peak = 0,0.
                self.offset = np.zeros(self.ix.shape)
                self.err = np.zeros(4)
                self.trace = np.zeros((len(self.walk),6,19))
                self.log = np.zeros((len(self.walk),2))
                self.q = self.angles()
                self.record = True
                for r in rows[start:end]:
                    window(r)
                self.record = False
                assert self.tick==10*len(self.walk)
                if self.wave is not None:
                    np.testing.assert_array_equal(self.sent,self.wave)
                if arm==next(iter(self.arms)):
                    steering = self.sent
                elif start<end:
                    np.testing.assert_array_equal(steering,self.sent)
                key = f"{h}_{i}_{arm}_"
                a = self.trace
                front = a[:,self.legs,:]
                compact = np.column_stack([a[:,:,11]/10,front[:,:,13]*[1,-1]/(10*self.weight),
                          front[:,:,17].sum(1)/(10*self.weight),
                          (a[:,:3,15]+a[:,3:,15])/(10*self.weight)])
                if arm=="sham":
                    self.out[key+"sent"] = np.asarray(self.sent)
                else:
                    self.out[key+"request"] = self.log
                self.out.update({key+"trace":compact,key+"checks":np.r_[self.err,self.peak],
                                 key+"poses":np.array(poses[i:end+1]),key+"control":np.array(control[i:end]),
                                 key+"up":np.array(up[i*50:end*50+1])})
                self.wave = None
        # The last replay was the original unmodified trajectory.


def run(seed,controller):
    assert seed in SEEDS
    for history in "NH":
        d = commands(seed,"memory")
        if history=="N":
            d["target"] = 0.
            d["clear_turn"] = False
        output = {}
        simulate(seed,"memory",controller.exp,d,probe=controller(seed,history,{},output))
        for h in ("HS" if history=="H" else "N"):
            np.savez_compressed(path(controller.exp,seed,h),**{k[2:]:v for k,v in output.items() if k.startswith(h+"_")})


if __name__=="__main__":
    run(int(sys.argv[1]),Reflex)
