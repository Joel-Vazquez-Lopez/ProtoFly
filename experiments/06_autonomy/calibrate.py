"""Replay intact commands with the A20 calibration."""
import pandas as pd
import numpy as np
from matched import groups,SEEDS
from withdrawal_report import read
from protofly.agents.steering_calibration import SteeringCalibration


def compare(l,r,q,controller=SteeringCalibration):
    raw = np.clip(.4*(l-r),-1,1)
    def apply(a,b):
        ctrl = controller()
        return np.array([ctrl.step(x,y,z) for x,y,z in zip(a,b,q,strict=True)])
    changed = apply(l,r)
    np.testing.assert_array_equal(changed,-apply(r,l))
    return raw,changed


def history(name,controller=SteeringCalibration):
    d = read(name)
    return compare(d.dna_l.to_numpy(),d.dna_r.to_numpy(),np.zeros(len(d)),controller)


def audit(controller=SteeringCalibration):
    rows = []
    def add(name,kind,x,y):
        ratio = abs(y.sum()/x.sum()) if x.sum() else 0
        if kind=="air":
            ok = ratio<=.2 and y.std()>=.1
        elif kind=="rest":
            ok = not y.any()
        else:
            ok = ratio>=.9 and y.sum()*(1 if kind=="left" else -1)>0
        rows.append([name,kind,x.sum(),y.sum(),ratio,y.std(),ok])
    for name in ["off","withdraw","repeat"]:
        x,y = history(name,controller)
        add(name,"rest" if name=="off" else "air",x[21:],y[21:])
        if name=="off":
            assert not y.any()
    for seed in SEEDS:
        for kind in ["air","left","right"]:
            stem = f"a06-{seed}" if kind=="air" else f"a10-{seed}-intact-{kind}"
            with np.load(f"docs/phase2-{stem}.npz") as f:
                t,r = f["t"],f["root"]
                n = 200 if kind=="air" else 20
                values = [np.bincount(t[r==root]//500,minlength=n) for root in groups(seed)["DNa02"][0][0]]
                q = np.zeros(n) if kind=="air" else np.bincount(f["ot"]//500,minlength=n)/len(f["orns"])
            x,y = compare(*values,q,controller)
            start = 20 if kind=="air" else 10
            add(str(seed),kind,x[start:],y[start:])
        a,b = rows[-2:]
        ratio = (a[3]-b[3])/(a[2]-b[2])
        rows.append([str(seed),"contrast",a[2]-b[2],a[3]-b[3],ratio,np.nan,ratio>=.9])
    return pd.DataFrame(rows,columns="history condition raw adjusted ratio sd passed".split())


if __name__=="__main__":
    d = audit()
    print(d.round(4).to_string(index=False))
    d.to_csv("docs/phase2-a20-summary.csv",index=False)
