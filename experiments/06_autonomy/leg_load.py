"""A61. External contact wrenches about the single fly's centre of mass."""
import numpy as np

LEGS = ["lf","lm","lh","rf","rm","rh"]


def target(axis,moments):
    proj = moments@axis/max(.1,np.linalg.norm(axis))
    scale = np.linalg.norm(moments,axis=1).sum()
    return 1-.60*np.maximum(proj,0)/scale if scale>0 else np.ones(6)


class Contacts:
    def __init__(self,sim,fly):
        import mujoco as mj
        self.sim,self.fly,self.mj = sim,fly,mj
        self.ground = set(sim._internal_ground_geom_ids)
        self.legs = {}
        self.segments = []
        for seg,geoms in fly.bodyseg_to_mjcfgeom.items():
            if seg.is_leg():
                for geom in geoms:
                    gid = mj.mj_name2id(sim.mj_model,mj.mjtObj.mjOBJ_GEOM,geom.name)
                    assert gid>=0
                    self.legs[gid] = LEGS.index(seg.pos)
                self.segments.append(seg)
        assert set(self.legs.values())==set(range(6))
        assert len(sim.world.fly_lookup)==1 and sim.mj_model.body_mass[0]==0
        self.wrench = np.zeros(6)
        self.rows = []
        self.samples = []

    def read(self,tick,q,save=False):
        sim = self.sim
        # Flat world with one fly. Exclude the static world body.
        mass = sim.mj_model.body_mass[1:]
        com = mass@sim.mj_data.xipos[1:]/mass.sum()
        contacts = sim.mj_data.contact
        total = np.zeros((6,6))
        check = save or tick%500==0
        for j in range(sim.mj_data.ncon):
            c = contacts[j]
            if c.exclude:
                continue
            g1,g2 = int(c.geom1),int(c.geom2)
            if g1 in self.ground and g2 in self.legs:
                gid,sign = g2,1
            elif g2 in self.ground and g1 in self.legs:
                gid,sign = g1,-1
            else:
                continue
            leg = self.legs[gid]
            self.mj.mj_contactForce(sim.mj_model,sim.mj_data,j,self.wrench)
            f,m = sign*(self.wrench.reshape(2,3)@c.frame.reshape(3,3))
            arm = c.pos-com
            total[leg,:3] += f
            total[leg,3:] += np.cross(arm,f)+m
            if save:
                self.rows.append([tick,leg,*c.pos,*f,*m])
        if check:
            other = sim.get_bodysegment_contact_forces(self.fly.name,self.segments)
            by_leg = np.zeros((6,3))
            for seg,f in zip(self.segments,other):
                by_leg[LEGS.index(seg.pos)] += f
            np.testing.assert_allclose(total[:,:3],by_leg,atol=1e-8,rtol=1e-9)
        if save:
            self.samples.append([tick,*com,*total.ravel()])
        w,x,y,z = q
        axis = np.array([2*(w*x-y*z),2*(x*z+w*y)])
        m = total[:,3:5]
        return target(axis,m),np.r_[axis,m.ravel()]
