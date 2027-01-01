"""A111. Fixed and mirrored lateral changes to the first two front swings."""
import sys
import numpy as np
from leg_asymmetry import Trace, SEEDS, path, simulate, commands

BASE = "docs/phase2-a111-"
PATTERNS = {"sham":(0,0),"widen":(1,1),"narrow":(-1,-1),"left":(1,-1),"right":(-1,1)}


def solve(j,goal):
    return np.clip(j.T@np.linalg.solve(j@j.T+.04*np.eye(3),goal),-.04,.04)


def pulses(size,angles,signs,plans):
    p = np.zeros((size,500,angles))
    for window,(leg,ix,v) in enumerate(plans):
        age = np.arange(1,(size-window)*500+1)/10
        x = np.clip(np.minimum((age-20)/10,(70-age)/10),0,1)
        p[window:].reshape(-1,angles)[:,ix] += signs[leg//3]*np.outer(x*x*(3-2*x),v)
    return p


class Placement(Trace):
    exp = 111

    def setup(self,foot,gait,weight):
        super().setup(foot,gait,weight)
        self.foot = foot
        self.n = len(gait.order)
        self.kind = self.mj.mjtState.mjSTATE_INTEGRATION

    def snapshot(self):
        x = np.empty(self.mj.mj_stateSize(self.m,self.kind))
        self.mj.mj_getState(self.m,self.d,x,self.kind)
        return x

    def read(self):
        if self.prepare and self.tick%500==200:
            # At 20 ms the tripod with phase 0.7 is in swing.
            leg = self.swing
            foot = self.foot
            ix = foot.indices[leg]
            self.mj.mj_jacBody(self.m,self.d,foot.jac,None,self.tip[leg])
            j = foot.jac[:,foot.dofs[ix]].copy()
            c,s = self.d.xmat[self.th,[0,3]]
            goal = .03*self.sign[leg]*np.array([-s,c,0])/np.hypot(c,s)
            v = solve(j,goal)
            self.plans.append((leg,ix.copy(),v))
            self.details.append(np.r_[leg,ix,v,goal,j.ravel()])
        super().read()

    def branch(self,i,end,rows,window,restore,poses,up,control,sensor):
        active = [k for k in range(i,end) if rows[k].walking]
        start = active[0]+1 if len(active)>=2 else end
        size = max(len(active)-1,0)
        self.plans,self.details = [],[]
        for arm,signs in PATTERNS.items():
            if size==0 and arm!="sham":
                continue
            restore()
            self.wave = self.waves[i] if self.history=="H" else np.zeros(len(active)*500)
            self.index,self.sent = 0,[]
            for r in rows[i:start]:
                window(r)
            if arm=="sham":
                self.out[f"{i}_state"] = self.snapshot()
            else:
                np.testing.assert_array_equal(self.snapshot(),self.out[f"{i}_state"])
            pattern = (self.feedback_pattern(size,signs) if self.exp==112
                       else pulses(size,self.n,signs,self.plans))
            self.tick = 0
            self.err = np.zeros(4)
            self.trace = np.zeros(((end-start)*50,6,19))
            self.q = self.angles()
            self.record = True
            w = 0
            for r in rows[start:end]:
                self.prepare = arm=="sham" and r.walking and w<2
                if self.prepare:
                    self.swing = 0 if round(self.gait.tau/.05)%2 else 3
                if self.exp==112:
                    self.walk_now = r.walking
                window(r,pulse=pattern[w] if r.walking and arm!="sham" else None)
                w += int(r.walking)
            self.record = False
            assert w==size and len(self.plans)==min(2,w) and self.tick==len(self.trace)*10
            np.testing.assert_array_equal(self.sent,self.wave)
            assert not self.wave[500:].any()
            # Preserve ms contact, outward position and front moments only.
            a = self.trace
            contact = a[:,:,11]/10
            front = a[:,[0,3],:]
            compact = np.column_stack([contact,front[:,:,8],front[:,:,15].sum(1)/(10*self.weight),
                                        front[:,:,17].sum(1)/(10*self.weight)])
            key = f"{i}_{arm}_"
            if self.exp==112 and arm!="sham":
                self.out[key+"feedback"] = self.feedback
            self.out.update({key+"trace":compact,key+"checks":self.err,key+"sent":np.array(self.sent),
                             key+"poses":np.array(poses[i:end+1]),key+"control":np.array(control[i:end]),
                             key+"up":np.array(up[i*50:end*50+1])})
        self.out[f"{i}_plans"] = np.asarray(self.details).reshape(-1,39)
        self.wave = None
        restore()
        for r in rows[i:end]:
            window(r)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for history in ("N","H"):
        d = commands(seed,"memory")
        if history=="N":
            d["target"] = 0.
            d["clear_turn"] = False
        output = {}
        simulate(seed,"memory",111,d,probe=Placement(seed,history,{},output))
        np.savez_compressed(path(111,seed,history),**output)
