"""A84. Audit cumulative gait time at each strong reversal."""
import numpy as np
import pandas as pd

BASE = "docs/phase2-a84-"


def analyze():
    d = pd.read_csv("docs/phase2-a83-paired.csv").sort_values(["seed","epoch"])
    d["prior"] = d.groupby("seed").added.cumsum()-d.added
    d["group"] = np.select([d.added>0,d.prior==0,d.prior%2==1],["current","prefix","opposite"],default="same")
    offsets = []
    with np.load("docs/phase2-a81-memory.npz") as a, np.load("docs/phase2-a83-memory.npz") as b:
        for seed,h in d.groupby("seed"):
            k = f"{seed}_memory_"
            x,y = a[k+"control"],b[k+"control"]
            diff = y[:,3]-x[:,3]
            assert (diff>=0).all()
            end = next(iter(np.flatnonzero(diff)),len(diff))
            np.testing.assert_allclose(a[k+"poses"][:end+1],b[k+"poses"][:end+1],atol=1e-7,rtol=0)
            for r in h.itertuples():
                dt = y[r.start-1,0]-x[r.start-1,0]
                assert abs(dt-.05*r.prior)<1e-8
                offsets.append(dt)
    d["gait_delta"] = offsets
    d = d[d.epoch>0].reset_index(drop=True)
    s = d.assign(gains=d.change==1,losses=d.change==-1).groupby("group").agg(
        n=("seed","size"),correct=("correct_memory","sum"),losses=("losses","sum"),gains=("gains","sum"))
    s["loss_rate"] = s.losses/s.correct
    s["gain_rate"] = s.gains/(s.n-s.correct)
    return dict(turns=d,groups=s.reset_index())


if __name__=="__main__":
    f = analyze()
    for name,d in f.items():
        d.to_csv(BASE+name+".csv",index=False)
    print(f["groups"].to_string(index=False))
