"""A21. Measured physical consequences of A20 with unchanged forward commands."""
import sys
import pandas as pd
import numpy as np
from steering import NAMES,simulate,read
from calibrate import history,SteeringCalibration


def trace(name,trim=0.,controller=SteeringCalibration):
    d = read(name)
    d["target"] = np.clip(history(name,controller)[1]+trim*d.walking,-1,1)
    with np.load(f"docs/phase2-{name}.npz") as f:
        dt = float(f["dt"])
    retain = (1-dt/.1)**round(.05/dt)
    y = [0.]
    for x in d.target.iloc[1:]:
        y.append(x+(y[-1]-x)*retain)
    d["turn"] = y
    return d


def audit(data,trims=None,controller=SteeringCalibration):
    rows = []
    with np.load("docs/phase2-a03.npz") as original:
        for name in NAMES:
            d = trace(name,trims[name] if trims else 0.,controller)
            for mode,a in [("raw",original[name+"_original"]),("adjusted",data[name])]:
                assert a.shape==(1201,7) and np.isfinite(a).all()
                np.testing.assert_allclose(a[:,0],d.brain_s,atol=1e-7,rtol=0)
                if mode=="adjusted":
                    np.testing.assert_allclose(a[:,1],d.turn,atol=1e-8,rtol=0)
                changes = np.diff(np.unwrap(a[:,5]))/(2*np.pi)
                xy = a[:,2:4]
                path = np.linalg.norm(np.diff(xy,axis=0),axis=1).sum()
                displacement = np.linalg.norm(xy[-1]-xy[0])
                v = np.array([abs(changes.sum()),path,displacement])
                if mode=="raw":
                    base = v
                rot,length,distance = v/base
                ok = a[:,6].min()>=.8 and rot<=.2 and length>=.7 and distance>=2
                rows.append([name,mode,changes.sum(),abs(changes).sum(),path,displacement,
                             *np.ptp(xy,axis=0),a[:,6].min(),rot,length,distance,ok])
    return pd.DataFrame(rows,columns=("name mode turns absolute_turns path displacement span_x span_y min_up "
                                      "rotation_ratio path_ratio displacement_ratio passed").split())


if __name__=="__main__":
    arg = sys.argv[1]
    if arg in NAMES:
        simulate(arg,trace(arg),{"adjusted":1})
    else:
        data = {n:pd.read_csv(f"results/phase2_{n}_adjusted.csv",float_precision="round_trip").to_numpy() for n in NAMES}
        d = audit(data)
        print(d.round(3).to_string(index=False))
        d.to_csv("docs/phase2-a21-summary.csv",index=False)
        np.savez_compressed("docs/phase2-a21.npz",**data)
