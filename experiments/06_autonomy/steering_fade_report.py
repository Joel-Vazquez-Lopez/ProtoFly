"""A105. Check smooth steering removal against the A104 branches."""
import numpy as np
import pandas as pd
import steering_removal_report as abrupt

BASE = "docs/phase2-a105-"


def analyze(data):
    with np.load(abrupt.BASE+"body.npz") as original:
        for seed,f in data.items():
            for key,x in f.items():
                if "_zero_" not in key:
                    abrupt.check(x,original[f"{seed}_{key}"])
    frames = abrupt.analyze(data,fade=True)
    t = frames["turns"]
    prior = pd.read_csv(abrupt.BASE+"turns.csv")
    abrupt.check(t[["seed","epoch","original"]],prior[["seed","epoch","original"]])
    exposed = t.walking_ms>0
    g = t[exposed]
    smaller = (g.zero_jump<prior.loc[exposed,"zero_jump"]).sum()
    ratio = g.zero_jump.median()/g.original_jump.median()
    stable = not t.unstable.any()
    valid = stable and ratio<=1.25 and smaller>=.9*len(g)
    frames["jumps"] = pd.DataFrame([dict(n=len(g),smaller=smaller,ratio=ratio,
        original=g.original_jump.median(),abrupt=prior.loc[exposed,"zero_jump"].median(),
        smooth=g.zero_jump.median(),stable=stable,passed=valid)])
    post = t[t.walking_ms>=100]
    assert post.post_right.notna().all()
    late = post.groupby("side").post_right.agg(["size","median"]).reset_index()
    late["histories"] = (post.groupby("seed").post_right.median()>0).sum()
    late["passed"] = valid and late["median"].min()>=.05 and late.histories.min()>=12
    frames["post"] = late
    return frames


if __name__=="__main__":
    data = {}
    for seed in abrupt.SEEDS:
        with np.load(abrupt.path(105,seed,"removal")) as f:
            data[seed] = dict(f)
    frames = analyze(data)
    np.savez_compressed(BASE+"body.npz",**{f"{s}_{k}":v for s in data for k,v in data[s].items()})
    for key,d in frames.items():
        d.to_csv(BASE+key+".csv",index=False)
        if key not in ("turns","histories"):
            print(d.to_string(index=False))
