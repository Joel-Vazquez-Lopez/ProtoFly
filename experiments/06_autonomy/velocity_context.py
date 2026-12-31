"""A94. Descriptive walking-state comparison, stratified by recording."""
import numpy as np
import pandas as pd
from momentum_report import BASE, panel

OUT = "docs/phase2-a94-"


def analyze():
    d = pd.read_csv(BASE+"turns.csv")
    lookup = d.set_index(["seed","request","epoch","history"],verify_integrity=True)
    rows = []
    with np.load(BASE+"forks.npz") as f:
        for r in panel().itertuples():
            steps = []
            effects = []
            for h in ["native","return"]:
                k = f"{r.seed}_{r.request}_{r.start}_{h}_"
                steps.extend(f[k+a+"_control"][0,3] for a in ["sham","swap"])
                x = lookup.loc[r.seed,r.request,r.epoch,h]
                effects.append([x.velocity_change,abs(x.delta50),abs(x.delta)])
            assert len(set(steps))==1
            np.testing.assert_allclose(effects[0][0],effects[1][0],rtol=0,atol=1e-8)
            speed,early,end = np.mean(effects,axis=0)
            rows.append([r.seed,r.request,r.epoch,r.lag,r.side,bool(steps[0]),speed,early,end,
                         end/speed if speed>=.1 else np.nan])
    p = pd.DataFrame(rows,columns="seed request epoch lag side walking speed early endpoint normalized".split())
    summary = p.groupby("walking").agg(pairs=("request","size"),seeds=("seed","nunique"),
        speed=("speed","median"),early=("early","median"),endpoint=("endpoint","median"),
        normalized=("normalized","median"),included=("normalized","count"))
    summary["targets"] = p.drop_duplicates(["seed","epoch"]).groupby("walking").size()
    within = p.pivot_table(index="seed",columns="walking",values="endpoint",aggfunc="median").rename(
        columns={True:"walking",False:"stopped"}).rename_axis(columns=None)
    within["difference"] = within.walking-within.stopped
    n = within.difference.count()
    direction = np.sign(summary.endpoint.loc[True]-summary.endpoint.loc[False])
    agree = (direction*within.difference>0).sum()
    delta = summary.endpoint.max()-summary.endpoint.min()
    norm = np.sign(summary.normalized.loc[True]-summary.normalized.loc[False])
    tests = [("minimum_pairs",summary.pairs.min(),20),("twice",summary.endpoint.max(),2*summary.endpoint.min()),
             ("gap",delta,.01),("recordings",n,8),("agree",agree,.75*n),("normalized",direction*norm,1)]
    gates = pd.DataFrame(tests,columns=["criterion","observed","threshold"])
    gates["passed"] = gates.observed>=gates.threshold
    timing = d.assign(early=d.delta50.abs()>=.05,late=d.delta.abs()>=.05).groupby(
        ["early","late"]).size().reset_index(name="interventions")
    return dict(pairs=p,summary=summary.reset_index(),within=within.reset_index(),gates=gates,timing=timing)


if __name__=="__main__":
    for name,v in analyze().items():
        v.to_csv(OUT+name+".csv",index=False)
        if name not in ("pairs","within"):
            print(v.to_string(index=False))
