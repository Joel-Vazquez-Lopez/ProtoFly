"""A100. Integrate ground moments and compare them to independent momentum changes."""
import sys
import numpy as np
from burst import commands
from noisy import schedule, SEEDS
from handover import simulate, path
from leg_load import LEGS

BASE = "docs/phase2-a100-"
# Per-leg fields are impulse of Fx, Fy, x*Fy, -y*Fx, couple, positive and negative moment.
# Other fields are nonleg, constraint, actuator, passive, applied, cancel, absolute mismatch.
DT = .0001


class Torque:
    def __init__(self,seed):
        self.seed = seed
        plan = schedule(seed)
        self.lo,self.hi = plan[1][0]*500,plan[-3][1]*500
        n = (self.hi-self.lo)//10
        self.legs = np.zeros((n,6,7))
        self.other = np.zeros((n,7))
        self.momentum = np.zeros(n+1)
        self.samples = []
        self.checks = []
        self.wrench = np.zeros(6)
        self.total = np.zeros((7,5))

    def setup(self,foot):
        self.cs,self.mj,self.m,self.d = foot.contacts,foot.mj,foot.model,foot.data
        m = self.m
        free, = np.flatnonzero(m.jnt_type==self.mj.mjtJoint.mjJNT_FREE)
        self.root = m.jnt_bodyid[free]
        assert (m.body_rootid[1:]==self.root).all() and m.jnt_dofadr[free]==0
        assert not m.opt.gravity[:2].any() and not self.d.xfrc_applied.any()

    def read(self,tick):
        if tick<self.lo or tick>self.hi:
            return
        mj,m,d,root = self.mj,self.m,self.d,self.root
        # The solver's contact, cvel and position caches are for the start of this tick.
        # Read before the next step rebuilds them. The extra boundary supplies final H.
        j = (tick-self.lo)//10
        if tick%10==0:
            mj.mj_subtreeVel(m,d)
            self.momentum[j] = d.subtree_angmom[root,2]
        if tick==self.hi:
            return
        sample = tick%500==0
        cs = self.cs
        com = d.subtree_com[root]
        total = self.total
        total.fill(0.)
        for k,c in enumerate(d.contact):
            if c.exclude or c.efc_address<0:
                continue
            g,h = int(c.geom1),int(c.geom2)
            if g in cs.ground:
                gid,sign = h,1
            elif h in cs.ground:
                gid,sign = g,-1
            else:
                continue
            leg = cs.legs.get(gid,6)
            mj.mj_contactForce(m,d,k,self.wrench)
            force,couple = (self.wrench.reshape(2,3)@c.frame.reshape(3,3))*sign
            x,y = c.pos[0]-com[0],c.pos[1]-com[1]
            fx,fy = force[:2]
            row = total[leg]
            row[0]+=fx
            row[1]+=fy
            row[2]+=x*fy
            row[3]-=y*fx
            row[4]+=couple[2]
            if sample:
                self.samples.append([tick,leg,x,y,fx,fy,couple[2]])
        if sample:
            check = np.zeros((6,2))
            measured = cs.sim.get_bodysegment_contact_forces(cs.fly.name,cs.segments)
            for seg,f in zip(cs.segments,measured):
                check[LEGS.index(seg.pos)] += f[:2]
            np.testing.assert_allclose(total[:6,:2],check,atol=1e-7,rtol=1e-8)
            self.checks.append([tick,np.max(abs(total[:6,:2]-check)),*total[:6,2:].sum(axis=1)])
        tau = total[:,2:].sum(axis=1)
        positive = np.maximum(0,tau[:6])
        negative = np.maximum(0,-tau[:6])
        self.legs[j,:,:5] += total[:6]
        self.legs[j,:,5] += positive
        self.legs[j,:,6] += negative
        rx,ry = d.xpos[root,:2]-com[:2]
        z = d.xmat[root,6:9]
        def wrench(q):
            return z@q[3:6]+rx*q[1]-ry*q[0]
        constraint = wrench(d.qfrc_constraint)
        self.other[j] += (tau[6],constraint,wrench(d.qfrc_actuator),wrench(d.qfrc_passive),
                          wrench(d.qfrc_applied),2*min(positive.sum(),negative.sum()),abs(tau.sum()-constraint))

    def finish(self,poses,control,up):
        with np.load("docs/phase2-a81-memory.npz") as f:
            for name,x in [("poses",poses),("control",control),("up",up)]:
                np.testing.assert_allclose(x,f[f"{self.seed}_memory_{name}"],rtol=0,atol=1e-7)
        np.savez_compressed(path(100,self.seed,"torque"),legs=self.legs*DT,other=self.other*DT,
                            momentum=self.momentum,samples=self.samples,checks=self.checks,
                            poses=poses,control=control,up=up)
        print(self.seed,"verified",flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    simulate(seed,"memory",100,commands(seed,"memory"),observer=Torque(seed))
