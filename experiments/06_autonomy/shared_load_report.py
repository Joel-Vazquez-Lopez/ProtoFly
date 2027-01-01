"""A115. Independent reconstruction of pooled load histories and matched effects."""
import numpy as np
import pandas as pd
import load_reflex_report as baseline
from load_reflex_report import check, reference, schedule, SEEDS, path
from shared_load import ARMS, BASE

ACTIVE = ["shared","local"]
KEY = ["seed","epoch"]
INDEX = KEY+["history","arm"]


def reconstruct(t,walk):
    # Prefix sums restricted to the current uninterrupted walking bout.
    on = (t[:,[0,3]]>0)&walk[:,None]
    end = np.arange(len(t))
    last_pause = np.maximum.accumulate(np.where(walk,0,end+1))
    start = np.maximum(end-50,np.r_[0,last_pause[:-1]])
    def sums(x):
        c = np.vstack([np.zeros(2),np.cumsum(x,axis=0)])
        return c[end]-c[start]
    counts = sums(on)
    forces = sums(t[:,6:8]*on)/np.maximum(counts,1)
    valid = walk[:,None]&np.vstack([np.zeros((1,2),bool),on[:-1]])
    both = (counts>0).all(1)
    avg = np.where(both[:,None],forces.mean(1,keepdims=True),forces)
    local,shared = [np.clip(x*.1,-.03,.03)*valid for x in (forces,avg)]
    return local,shared,valid,both


def verify(seed,h,f,old,prior,previous,stats):
    for key,v in f.items():
        if "_sham_" in key:
            check(v,previous[f"{seed}_{key}"])
    def rebuild(t,walk,arm,s,j,history):
        local,shared,valid,both = reconstruct(t,walk)
        changed = abs(shared-local)>1e-12
        assert not changed[~both].any()
        early = t[np.flatnonzero(walk)[:100],6:8]
        net = abs(early.sum(1))
        cancel = abs(early).sum(1)-net
        stats.append([s,j,history,arm,valid.sum(),valid[both].sum(),changed.sum(),
                      net.mean() if len(net) else np.nan,cancel.mean() if len(net) else np.nan])
        return {"local":local,"shared":shared,"sham":np.zeros_like(local)}[arm]
    return baseline.verify(seed,h,f,old,prior,ARMS,rebuild)


def score(turns,stats):
    extra = pd.DataFrame(stats,columns=INDEX+["eligible","bilateral","changed","net","cancel"])
    t = turns.merge(extra,on=INDEX,validate="one_to_one")
    check(2*t.load.dropna(),(t.net+t.cancel).dropna(),1e-12)
    out = baseline.compare(t.drop(columns="load").rename(columns={"net":"load"}),ACTIVE,715000,False)
    p = out["pairs"]
    previous = pd.read_csv("docs/phase2-a114-pairs.csv").query('arm=="yield"').set_index(KEY)
    gates = out["gates"].rename(columns={"N_load":"N_net","H_load":"H_net"})
    for a in ACTIVE:
        sel = p.arm==a
        idx = p[sel].set_index(KEY).index
        for metric in ("yaw","lateral"):
            p.loc[sel,metric+"_vs_A114"] = p.loc[sel,metric].to_numpy()-previous.loc[idx,metric].to_numpy()
        for h in "NH":
            for metric in ["load","cancel"]:
                v = t[t.history==h].pivot(index=KEY,columns="arm",values=metric)
                p.loc[sel,h+"_"+metric+"_change"] = (v.sham-v[a]).loc[idx].to_numpy()
    p.rename(columns={"N_load":"N_net","H_load":"H_net"},inplace=True)
    by = t.groupby(["arm","history"])
    coverage = by[["eligible","bilateral","changed"]].sum()
    coverage["turns"] = by.size()
    coverage["delivered"] = by.changed.apply(lambda x:(x>0).sum())
    coverage["fraction"] = coverage.delivered/coverage.turns
    delivered = min(coverage.loc[("shared",h),"fraction"] for h in "NH")>=.75
    x = p.pivot(index=KEY,columns="arm",values="yaw")
    groups = [np.flatnonzero(x.index.get_level_values("seed")==s) for s in SEEDS]
    delta = (x.shared-x.local).to_numpy()
    draws = np.random.default_rng(715000).integers(16,size=(10000,16))
    samples = [np.median(delta[np.concatenate([groups[k] for k in draw])]) for draw in draws]
    lo,hi = np.percentile(samples,[1.25,98.75])
    g = gates.set_index("arm").loc["shared"]
    check(g.advantage,np.median(delta))
    success = bool(g.passed and delivered and lo>0 and g.torque_adv>0)
    out["coordination"] = pd.DataFrame([dict(delivered=delivered,advantage=g.advantage,low=lo,high=hi,
                                             torque_adv=g.torque_adv,passed=success)])
    out["gates"] = gates
    out["coverage"] = coverage.reset_index()
    out["details"] = extra
    return out


def analyze(archived):
    from contextlib import ExitStack
    stats = []
    with ExitStack() as stack:
        previous = {h:stack.enter_context(np.load(f"docs/phase2-a114-{h}.npz")) for h in "NHS"}
        def replay(s,h,f,old,prior):
            return verify(s,h,f,old,prior,previous[h],stats)
        return baseline.analyze(archived,115,BASE,replay,lambda t:score(t,stats))


if __name__=="__main__":
    for key,d in analyze(False).items():
        d.to_csv(BASE+key+".csv",index=False)
        if len(d)<10:
            print(d.round(6).to_string(index=False))
