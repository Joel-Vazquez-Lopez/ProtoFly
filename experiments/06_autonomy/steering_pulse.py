"""A79 matched deterministic steering probe. No A74 inputs."""
import sys
import numpy as np
import pandas as pd
from handover import path, simulate

BASE = "docs/phase2-a79-"
LEVELS = (0, 1, -1, 2, -2, 3, -3, 4, -4)


def pulses(onset, level):
    rows = [(0,False,0.,False,.1,0.)]
    for i in range(onset+10):
        target = 0. if i<onset else level/5
        turn = target+(rows[-1][-1]-target)*(.999**500)
        rows.append((i+1,True,target,False,.1,turn))
    return pd.DataFrame(rows,columns="step walking target clear_turn turn_tau turn".split())


def run(onset):
    for level in LEVELS:
        if not path(79,onset,level).exists():
            simulate(onset,level,79,pulses(onset,level))


def audit(data):
    rows,pairs = [],[]
    for onset in (20,21):
        yaw = {}
        for level in LEVELS:
            k = f"{onset}_{level}_"
            a,u,c = (data[k+key] for key in ["poses","up","control"])
            assert a.shape==(onset+11,7) and len(u)==50*(onset+10)
            np.testing.assert_allclose(a[:,0],np.arange(len(a))*.05,atol=1e-8,rtol=0)
            np.testing.assert_allclose(a[:,1],pulses(onset,level).turn,atol=1e-9,rtol=0)
            np.testing.assert_allclose(a[1:,6],u[49::50],atol=1e-9,rtol=0)
            np.testing.assert_allclose(c[:,0],np.arange(1,len(a))*.05,atol=1e-9,rtol=0)
            np.testing.assert_allclose(a[:onset+1],data[f"{onset}_0_poses"][:onset+1],atol=1e-7,rtol=0)
            np.testing.assert_allclose(u[:50*onset],data[f"{onset}_0_up"][:50*onset],atol=1e-7,rtol=0)
            theta = np.unwrap(a[onset:,5])
            v = np.diff(a[onset:,2]+1j*a[onset:,3])*np.exp(-.5j*(theta[1:]+theta[:-1]))
            yaw[level] = np.array([theta[2]-theta[0],theta[-1]-theta[0]])
            adjusted = np.sign(level)*(yaw[level]-yaw[0])
            rows.append([onset*50,level/5,*yaw[level],*adjusted,v.real.sum()/.5,u.min()])
        for i in range(1,5):
            l,r = yaw[i][-1]-yaw[0][-1],yaw[0][-1]-yaw[-i][-1]
            diff = abs(l-r)/max(1e-12,.5*(abs(l)+abs(r)))
            pairs.append([onset*50,i/5,l,r,diff,diff<=.20,l<r])
    return dict(pulses=pd.DataFrame(rows,columns="onset target yaw100 yaw500 aligned100 aligned500 speed min_up".split()),
                pairs=pd.DataFrame(pairs,columns="onset magnitude left right relative_gap symmetric left_lower".split()))


def publish():
    data = {}
    for onset in (20,21):
        for level in LEVELS:
            with np.load(path(79,onset,level)) as f:
                for key in ("poses","up","control","events","gains","sensor"):
                    x = f[key]
                    if key in ("gains","sensor"):
                        x = x[:(onset+10)*50+1]
                    data[f"{onset}_{level}_{key}"] = x
    frames = audit(data)
    np.savez_compressed(BASE+"body.npz",**data)
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv", index=False)
        print(d.round(4).to_string(index=False))


if __name__=="__main__":
    if len(sys.argv)>1:
        onset = int(sys.argv[1])
        assert onset in (20,21)
        run(onset)
    else:
        publish()
