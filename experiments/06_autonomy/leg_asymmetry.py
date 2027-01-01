"""A110. Joint angles, distal tarsi and ground forces at matched gait phases."""
import sys
import numpy as np
import pandas as pd
from motion_cross import Motion, SEEDS, path, simulate, commands
from leg_load import LEGS

BASE = "docs/phase2-a110-"
JOINTS = ["coxa-yaw","coxa-pitch","coxa-roll","femur-pitch","femur-roll","tibia-pitch","tarsus-pitch"]
GEOMETRY = JOINTS+["forward","outward","height","reach"]
FIELDS = GEOMETRY+["contact","Fx","Fout","Fz","moment","yFx","minus_xFy","couple"]
MIRROR = np.array([-1 if v.endswith(("yaw","roll")) or v in FIELDS[15:] else 1 for v in FIELDS])


class Trace(Motion):
    exp = 110

    def setup(self,foot,gait,weight):
        from protofly.agents.nmf_gait import _joint_key
        from flygym.anatomy import BodySegment
        super().setup(foot,gait,weight)
        cs = self.cs = foot.contacts
        self.tarsi = foot.tarsi
        self.th = cs.sim._internal_bodyids_by_fly[cs.fly.name][cs.fly.get_bodysegs_order().index(BodySegment("c_thorax"))]
        self.root = self.m.body_rootid[self.th]
        ids = self.m.dof_jntid[foot.dofs]
        lookup = {_joint_key(d.name):j for d,j in zip(gait.order,ids)}
        order = np.array([[lookup[leg,key] for key in JOINTS] for leg in LEGS])
        self.addr = self.m.jnt_qposadr[order]
        ref = pd.read_csv("docs/phase2-a96-mapping.csv").set_index(["leg","joint"])
        np.testing.assert_array_equal(self.addr,[[ref.loc[(leg,key),"qpos"] for key in JOINTS] for leg in LEGS])
        self.coxa = self.m.jnt_bodyid[order[:,0]]
        self.tip = np.array([foot.tip[i] for i in range(6)])
        self.sign = np.array([1.,1.,1.,-1.,-1.,-1.])
        self.out["weight"] = weight
        self.out["addr"] = self.addr
        self.total = np.zeros((7,7))

    def angles(self):
        return self.d.qpos[self.addr].copy()

    def read(self):
        d,cs = self.d,self.cs
        k = self.tick
        row = self.trace[k//10]
        # Contact and body transforms are cached at the start of this solver step.
        c,s = d.xmat[self.th,[0,3]]
        norm = np.hypot(c,s)
        c,s = c/norm,s/norm
        if k%10==0:
            row[:,:7] = self.q
            tip = d.xpos[self.tip]
            v = tip-d.xpos[self.th]
            row[:,7] = c*v[:,0]+s*v[:,1]
            row[:,8] = self.sign*(c*v[:,1]-s*v[:,0])
            row[:,9] = v[:,2]
            row[:,10] = np.linalg.norm(tip-d.xpos[self.coxa],axis=1)
        if k%10==9:
            self.q = self.angles()
        com = d.subtree_com[self.root]
        total = self.total
        total.fill(0.)
        for ix,contact in enumerate(d.contact):
            if contact.exclude or contact.efc_address<0:
                continue
            g,h = int(contact.geom1),int(contact.geom2)
            if g in self.ground:
                gid,sign = h,1
            elif h in self.ground:
                gid,sign = g,-1
            else:
                continue
            leg = cs.legs.get(gid,6)
            self.mj.mj_contactForce(self.m,d,ix,self.wrench)
            f,m = (self.wrench.reshape(2,3)@contact.frame.reshape(3,3))*sign
            x,y = contact.pos[:2]-com[:2]
            a = total[leg]
            a[:3] += f
            a[3] += (c*y-s*x)*(c*f[0]+s*f[1])
            a[4] -= (c*x+s*y)*(c*f[1]-s*f[0])
            a[5] -= m[2]
            if self.exp==113 and leg in (0,3):
                self.contact(k,leg//3,gid,c*x+s*y,c*f[1]-s*f[0])
            if gid in self.tarsi:
                a[6] = 1.
        if k%500==0:
            by = np.zeros((6,3))
            forces = cs.sim.get_bodysegment_contact_forces(cs.fly.name,cs.segments)
            for seg,f in zip(cs.segments,forces):
                by[LEGS.index(seg.pos)] += f
            np.testing.assert_allclose(total[:6,:3],by,atol=1e-7,rtol=1e-8)
            self.err[3] = max(self.err[3],abs(total[:6,:3]-by).max())
        tau = total[:,3:6].sum(1)
        rx,ry = d.xpos[self.root,:2]-com[:2]
        q = d.qfrc_constraint
        constraint = d.xmat[self.root,6:9]@q[3:6]+rx*q[1]-ry*q[0]
        self.err[:3] += [abs(tau.sum()+constraint),abs(tau[:6]).sum(),abs(tau[6])]
        fx,fy,fz = total[:6,:3].T
        row[:,11] += total[:6,6]
        row[:,12] += c*fx+s*fy
        row[:,13] += self.sign*(c*fy-s*fx)
        row[:,14] += fz
        row[:,15] += tau[:6]
        row[:,16:] += total[:6,3:6]
        self.tick += 1

    def branch(self,i,end,rows,window,restore,poses,up,control,sensor):
        active = [k for k in range(i,end) if rows[k].walking]
        start = active[0]+1 if len(active)>=2 else end
        restore()
        self.wave = self.waves[i] if self.history=="H" else np.zeros(len(active)*500)
        self.index,self.sent = 0,[]
        for r in rows[i:start]:
            window(r)
        if self.exp==113:
            self.begin((end-start)*500)
        self.tick = 0
        self.err = np.zeros(4)
        self.trace = np.zeros(((end-start)*50,6,len(FIELDS)))
        self.q = self.angles()
        self.record = True
        for r in rows[start:end]:
            window(r)
        self.record = False
        assert self.tick==len(self.trace)*10
        np.testing.assert_array_equal(self.sent,self.wave)
        assert not self.wave[500:].any()
        self.trace[:,:,11] /= 10
        self.trace[:,:,12:] /= 10*self.weight
        key = f"{i}_"
        self.out.update({key+"trace":self.trace,key+"checks":self.err,key+"sent":np.array(self.sent),
                         key+"poses":np.array(poses[i:end+1]),key+"control":np.array(control[i:end]),
                         key+"up":np.array(up[i*50:end*50+1])})
        self.wave = None
        if self.history=="H":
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
        simulate(seed,"memory",110,d,probe=Trace(seed,history,{},output))
        np.savez_compressed(path(110,seed,history),**output)
