"""A50. Replay the forward pair under matched sources and direct inhibition."""
import numpy as np
import pandas as pd
from adapt_screen import F, GE, N, inputs, loop
from cue_report import START, END
from recovery import walk, groups, SEEDS as ORDERS
from replication import SEEDS

BASE = "docs/phase2-a50-"


def drive(arr,rule):
    tick,e = arr
    mass = (e.syn_count*e.sign).to_numpy(dtype=float)
    mass[e.pre_root_id.isin(F)] = 0  # generated inside loop()
    if rule!="static":
        for source in GE:
            last,x = 0,1.
            for j in np.flatnonzero(e.pre_root_id.to_numpy()==source):
                k = tick[j]
                assert k>=last and mass[j]<0
                x = 1-(1-x)*np.exp(-(k-last)/800.)
                if rule=="continuous" or START<=k<END:
                    mass[j] *= 0 if rule=="omit" else x
                last,x = k,.4*x
    return np.bincount(tick,weights=mass,minlength=N)*.275


def run(edges,tag,seed,history):
    steer = groups(ORDERS[(seed-1)%2])["DNa02"][0][0].tolist()
    prefix = "a48" if history=="original" else "a50"
    actual,arr = inputs(edges,seed,F+steer,base=f"docs/phase2-{prefix}-{tag}-")
    ref = tag if history=="original" else "a49-"+tag
    with np.load(f"docs/phase2-{ref}-{seed}-0.25.npz") as f:
        for root,ticks in actual.items():
            np.testing.assert_array_equal(ticks,f["t"][f["root"]==root])
    links = edges[edges.pre_root_id.isin(F)&edges.post_root_id.isin(F)].set_index("pre_root_id").loc[F]
    np.testing.assert_array_equal(links.post_root_id,F[::-1])
    assert (links.sign==1).all()
    weights = links.syn_count.to_numpy()*.275
    left,right = [np.bincount(actual[r]//500,minlength=140) for r in steer]
    direction = np.repeat([1,-1],10)*(1 if (seed%2==1)==(tag=="a39") else -1)
    good = (left-right)[30:50]*direction>0
    rules = ["static","continuous"]
    if history=="original":
        rules.extend(["omit","cue_only"])
    rows = []
    for rule in rules:
        out = loop([drive(arr[r],rule) for r in F],weights)
        for root,ticks in zip(F,out):
            if (history,rule) in [("original","static"),("changed","continuous")]:
                np.testing.assert_array_equal(ticks,actual[root])
            if rule in ("omit","cue_only"):
                np.testing.assert_array_equal(ticks[ticks<START],actual[root][actual[root]<START])
        spikes = np.bincount(np.concatenate(out)//500,minlength=140)
        active = walk(spikes)
        air,cue = spikes[10:30].sum(),spikes[30:50].sum()
        w = active[30:50]
        before = active[70:80].sum()
        delay = next((k-79 for k in range(80,140) if active[k]),-1)
        resumed = active[10:30].sum()>=12 and before==0 and 1<=delay<=20
        rows.append([tag,seed,history,rule,air,cue,w.sum(),(w&good).sum(),w.sum()>=16 and cue>=.7*air,
                     active[10:30].sum(),before,delay,resumed,active[120:].sum()])
    return rows


def audit():
    edges = pd.read_csv("docs/phase2-a33-inputs.csv")
    rows = [row for tag in ("a39","a42") for seed in SEEDS for h in ("original","changed")
            for row in run(edges,tag,seed,h)]
    keys = ["sequence","seed"]
    d = pd.DataFrame(rows,columns=("sequence seed history rule air_spikes cue_spikes cue_walk joint restored "
                                   "air before first_bin resumed post3").split())
    a48 = pd.read_csv("docs/phase2-a48-paths.csv")
    a49 = pd.read_csv("docs/phase2-a49-summary.csv").set_index(keys)
    def select(h,r):
        return d[(d.history==h)&(d.rule==r)].set_index(keys)
    intact,omit,cue,full = [select("original",k) for k in ("static","omit","cue_only","continuous")]
    reset,changed = [select("changed",k) for k in ("static","continuous")]
    cols = ["air_spikes","cue_spikes","cue_walk","joint","restored"]
    for result,path in [(intact,"intact"),(omit,"direct")]:
        pd.testing.assert_frame_equal(result[cols],a48[a48.path==path].set_index(keys)[cols])
    cols += ["air","before","first_bin","resumed","post3"]
    pd.testing.assert_frame_equal(changed[cols],a49[cols])
    assert intact.before.eq(0).all() and changed.before.gt(0).sum()==11
    effects = pd.DataFrame(dict(residual=omit.cue_walk-cue.cue_walk,
                                outside=cue.cue_walk-full.cue_walk,
                                inputs=full.cue_walk-changed.cue_walk,
                                gap=omit.cue_walk-changed.cue_walk,
                                failed=changed.before.gt(0),
                                reproduced=changed.before.gt(0)&full.before.gt(0),
                                rescued=changed.before.gt(0)&reset.before.eq(0)))
    parts = ["residual","outside","inputs"]
    np.testing.assert_array_equal(effects[parts].sum(axis=1),effects.gap)
    checks = []
    for k in parts:
        share = effects[k].sum()/effects.gap.sum()
        count = (effects[k]>0).sum()
        checks.append([k,share,count,12,share>=.60 and count>=12])
    for k in ["reproduced","rescued"]:
        checks.append([k,np.nan,effects[k].sum(),8,effects[k].sum()>=8])
    return d,effects.reset_index(),pd.DataFrame(checks,columns="test gap_share count threshold passed".split())


if __name__=="__main__":
    d,e,g = audit()
    for name,frame in zip(["runs","effects","gates"],[d,e,g]):
        frame.to_csv(BASE+name+".csv",index=False)
    print(d.assign(stopped=d.before.eq(0)).groupby(["history","rule"])[
        ["air_spikes","cue_spikes","cue_walk","joint","restored","stopped","resumed"]].sum().to_string())
    print(e.groupby("sequence").sum(numeric_only=True).to_string())
    print(g.to_string(index=False))
