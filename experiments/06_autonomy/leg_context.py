"""A96. Use the local body model for joint identifiers, archives for all measurements."""
import sys
import numpy as np
import pandas as pd
from momentum import panel
from leg_load import LEGS
from yaw_swap import BASE as REF

BASE = "docs/phase2-a96-"
METRICS = ["angle","rate","contact","velocity"]


def mapping():
    import mujoco as mj
    from protofly.agents.nmf_gait import build_sim, _joint_key
    sim,fly,_ = build_sim()
    m = sim.mj_model
    rows = []
    for dof in fly.get_actuated_jointdofs_order("position"):
        leg,name = _joint_key(dof.name)
        j = m.joint(fly.jointdof_to_mjcfjoint[dof].name).id
        assert m.jnt_type[j]==mj.mjtJoint.mjJNT_HINGE
        rows.append([leg,name,m.jnt_qposadr[j],m.jnt_dofadr[j]])
    d = pd.DataFrame(rows,columns="leg joint qpos qvel".split())
    assert len(d)==42 and d.qpos.is_unique and d.qvel.is_unique
    assert (d.groupby("leg").size()==7).all()
    return d


def measure():
    ids = pd.read_csv(BASE+"mapping.csv")
    legs = [ids[ids.leg==leg] for leg in LEGS]
    rows = []
    with np.load(REF+"forks.npz") as data:
        for r in panel().itertuples():
            pair = []
            for h in ["native","return"]:
                k = f"{r.seed}_{r.request}_{r.start}_{h}_sham_"
                axis = data[k+"velocity"][0,6:8]
                heading = complex(*axis)/np.linalg.norm(axis)
                points = data[k+"points"]
                pair.append((data[k+"qpos"],data[k+"qvel"][0],points,heading))
            for i,(leg,ix) in enumerate(zip(LEGS,legs)):
                q,v,c = [],[],[]
                for pos,vel,points,heading in pair:
                    q.append(pos[ix.qpos.to_numpy()])
                    v.append(vel[ix.qvel.to_numpy()])
                    t = points[points[:,0]==i]
                    c.append(complex(*t[:,5:7].mean(axis=0))/heading if len(t) else None)
                angles = q[1]-q[0]
                angle = np.sqrt(np.mean(np.arctan2(np.sin(angles),np.cos(angles))**2))
                rate = np.sqrt(np.mean((v[1]-v[0])**2))
                velocity = abs(c[1]-c[0]) if None not in c else np.nan
                rows.append([r.seed,r.request,r.epoch,r.lag,r.side,r.large,leg,angle,rate,
                             (c[0] is None)!=(c[1] is None),velocity,c[0] is not None,c[1] is not None])
    return pd.DataFrame(rows,columns=("seed request epoch lag side large leg angle rate contact "
                                      "velocity native_contact returned_contact").split())


def analyze():
    d = measure()
    summary,gaps = [],[]
    first = d.sort_values(["lag","request"]).drop_duplicates(["seed","epoch","leg"])
    for leg in LEGS:
        for metric in METRICS:
            def group_stats(g):
                values = g.groupby("large")[metric]
                stat = values.mean() if metric=="contact" else values.median()
                return stat.get(False,np.nan),stat.get(True,np.nan)
            def difference(g):
                small,large = group_stats(g)
                return float(large)-float(small)
            def counts(frame,name):
                diff = []
                for s,g in frame.groupby("seed"):
                    value = difference(g)
                    gaps.append([leg,metric,name,s,value])
                    if np.isfinite(value):
                        diff.append(value)
                return len(diff),sum(x>0 for x in diff)
            h = d[d.leg==leg].dropna(subset=[metric])
            n,a = counts(h,"all")
            m,b = counts(first[first.leg==leg].dropna(subset=[metric]),"unique")
            splits = [difference(h[h[col]==x]) for col,x in [("lag",1),("lag",2),("side",1),("side",-1)]]
            small,large = group_stats(h)
            passed = (n>=10 and a>=.75*n and large>small and all(x>0 for x in splits)
                      and m>=8 and b>=.75*m)
            summary.append([leg,metric,len(h),h.large.sum(),small,large,n,a,m,b,*splits,passed])
    return dict(legs=d,summary=pd.DataFrame(summary,columns=("leg measure n large_n small large informative positive "
                "unique_n unique_positive next_gap second_gap left_gap right_gap passed").split()),
                gaps=pd.DataFrame(gaps,columns="leg measure sample seed difference".split()))


if __name__=="__main__":
    if "--map" in sys.argv:
        mapping().to_csv(BASE+"mapping.csv",index=False)
    else:
        frames = analyze()
        for name,d in frames.items():
            d.to_csv(BASE+name+".csv",index=False)
        print(frames["summary"].round(5).to_string(index=False))
