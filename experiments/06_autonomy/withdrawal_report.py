"""Audit the transition from stimulated to undriven dynamics."""
import numpy as np
import pandas as pd

import arena_report as arena


def read(name):
    return pd.read_csv("docs/phase2-"+name+".csv",float_precision="round_trip")


def audit():
    reference = read("on")
    rows = []
    for name in ["off","on","withdraw","repeat"]:
        d = read(name)
        with np.load(f"docs/phase2-{name}.npz") as f:
            s = arena.audit(name,d,**dict(f))
        if name=="withdraw":
            np.testing.assert_allclose(d.iloc[:101],reference.iloc[:101],atol=1e-7,rtol=0)
        first = arena.metrics(d,0,100)
        post = arena.metrics(d,100,1200)
        after = d.iloc[101:]
        yaw = np.unwrap(d.yaw.to_numpy())
        turns = (yaw[100]-yaw[0])/(2*np.pi)
        activity = after.loc[after.spikes>0,"brain_s"]
        stop = max(100,int(d.loc[d.walking==1,"step"].max())) if d.walking.any() else 100
        drift = arena.metrics(d,stop,1200)["path_mm"] if stop<1200 else 0
        rows.append(dict(condition=name,first_left=first["left"],first_right=first["right"],
                         first_turns=turns,turns=(yaw[-1]-yaw[0])/(2*np.pi),
                         bias=abs(turns)>=1 and turns*(first["left"]-first["right"])>0,
                         post_pulses=post["pulses"],post_spikes=post["spikes"],
                         post_forward=post["forward"],post_steering=post["left"]+post["right"],
                         first_active_s=activity.min() if len(activity) else -1,
                         last_active_s=activity.max() if len(activity) else -1,
                         post_walk_s=post["walking_s"],post_path_mm=post["path_mm"],
                         post_displacement_mm=post["displacement_mm"],residual_path_mm=drift,
                         final_spikes=s.spikes.iloc[-1],persistent=(d.spikes.to_numpy()[-200:].reshape(10,20).sum(1)>0).all(),
                         final_walk=s.qualifying.iloc[-1]>0))
    return pd.DataFrame(rows)


if __name__=="__main__":
    s = pd.concat([arena.publish(c) for c in ["withdraw","repeat"]],ignore_index=True)
    s.to_csv("docs/phase2-a02-summary.csv",index=False)
    d = audit()
    print(d.round(6).T.to_string())
    d.to_csv("docs/phase2-a02-transition.csv",index=False)
