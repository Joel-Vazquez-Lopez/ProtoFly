"""A95. Exchange heading rates while fixing thorax COM translation."""
import sys
import numpy as np
from momentum import Momentum, simulate, trace, SEEDS

BASE = "docs/phase2-a95-"


def heading_rate(axis,omega):
    derivative = np.cross(omega,axis)
    return (axis[0]*derivative[1]-axis[1]*derivative[0])/(axis[:2]@axis[:2])


class YawSwap(Momentum):
    exp = 95

    def setup(self,foot,thorax):
        super().setup(foot,thorax)
        self.foot = foot
        self.root = self.model.body_rootid[thorax]

    def motion(self):
        v = super().motion()
        axis = self.temp.xmat[self.thorax].reshape(3,3)[:,0]
        return np.r_[v[:6],axis,heading_rate(axis,v[:3])]

    def points(self):
        m,s = self.mj,self.temp
        cs = self.foot.contacts
        jac = np.empty((3,self.model.nv))
        rows = []
        for c in s.contact:
            a,b = int(c.geom1),int(c.geom2)
            if b in cs.ground:
                a,b = b,a
            if c.exclude or a not in cs.ground or b not in self.foot.tarsi:
                continue
            m.mj_jac(self.model,s,jac,None,c.pos,self.model.geom_bodyid[b])
            rows.append([cs.legs[b],b,*c.pos,*jac@s.qvel])
        return np.asarray(rows,dtype=float).reshape(-1,8)

    def intervene(self,key,donor=None):
        d,s = self.data,self.temp
        v = self.motion()
        points = self.points()
        pos,vel = d.qpos.copy(),d.qvel.copy()
        rotation = s.xmat[self.root].reshape(3,3).copy()
        centre = s.xipos[self.thorax].copy()
        arm = centre-s.xpos[self.root]
        dz = 0. if donor is None else donor[-1]-v[-1]
        omega = np.array([0.,0.,dz])
        x = self.xy.start
        d.qvel[x:x+6] = vel[x:x+6]+np.r_[-np.cross(omega,arm),rotation.T@omega]
        after = self.motion()
        shifted = self.points()
        np.testing.assert_array_equal(pos,d.qpos)
        np.testing.assert_array_equal(points[:,:5],shifted[:,:5])
        np.testing.assert_allclose(after[:6],v[:6]+np.r_[omega,np.zeros(3)],atol=1e-8,rtol=0)
        np.testing.assert_allclose(after[-1],v[-1]+dz,atol=1e-8,rtol=0)
        np.testing.assert_allclose(shifted[:,5:]-points[:,5:],np.cross(omega,points[:,2:5]-centre),atol=1e-8,rtol=0)
        for label,value in dict(velocity=np.stack([v,after]),qvel=np.stack([vel,d.qvel]),
                                xy=x,qpos=pos,centre=centre,arm=arm,rotation=rotation,
                                points=np.c_[points,shifted[:,5:]]).items():
            self.output[key+label] = value
        return v


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    simulate(seed,"memory",95,trace(seed),probe=YawSwap(seed))
