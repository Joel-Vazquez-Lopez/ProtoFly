"""Reconstruct A88 transitions and score whole trajectories."""
import numpy as np
import pandas as pd
from sensory_phase import trace, commands, signals, SEEDS, REF, WINDOWS
from handover_report import load
from stance_report import audit as score
from sustained_turn import onset
from coordination_report import motion

BASE = "docs/phase2-a88-"


def switches(seed):
    d = trace(seed)
    _,_,l,r = signals(seed,REF,WINDOWS)
    side = np.where((l+r>=1)&(abs(l-r)>=.4*(l+r)),np.sign(l-r),0)
    valid = np.flatnonzero((side!=0)&(side==np.r_[0,side[:-1]]))
    walk = d.walking.to_numpy()[1:]
    expected = np.zeros(WINDOWS,bool)
    for t,u in zip(valid,valid[1:]):
        if side[t]==side[u]:
            continue
        for j in range(u,min(WINDOWS,u+3)):
            if side[j]!=side[u]:
                break
            if walk[j]:
                expected[j]=True
                break
    np.testing.assert_array_equal(expected,d.switch.to_numpy()[1:])
    return expected,side


def audit(data, trigger=switches):
    h,e,historical = score(data,["memory"],commands)
    h["upright_pause"] = h.upright & h.pause
    h["loss_ms"] = [next(iter(np.flatnonzero(data[f"{s}_memory_up"]<.8)+1),-1) for s in h.seed]
    old = pd.read_csv("docs/phase2-a81-epochs.csv").set_index(["seed","epoch"])
    raw = pd.read_csv("docs/phase2-a81-histories.csv")
    events,paired = [],[]
    with np.load("docs/phase2-a81-memory.npz") as f:
        for seed in SEEDS:
            k = f"{seed}_memory_"
            changed,side = trigger(seed)
            shifted = np.cumsum(changed)%2
            c = data[k+"control"]
            np.testing.assert_array_equal(c[:,[0,1,3]],f[k+"control"][:,[0,1,3]])
            np.testing.assert_array_equal(data[k+"poses"][:,1],f[k+"poses"][:,1])
            first = next(iter(np.flatnonzero(changed)),WINDOWS)
            for key,limit in [("poses",first+1),("up",first*50)]:
                np.testing.assert_allclose(data[k+key][:limit],f[k+key][:limit],atol=1e-7,rtol=0)
            walk = np.repeat(c[:,3].astype(bool),50)
            tau = np.cumsum(np.repeat(walk,10)*.0001)[9::10]
            offsets = np.pi*(np.arange(6)%2)[None,:]+np.pi*np.repeat(shifted,50)[:,None]
            phase = ((2*np.pi*10*tau[:,None]+offsets)%(2*np.pi))/(2*np.pi)
            feet = (phase<.6)|~walk[:,None]
            np.testing.assert_array_equal(feet,data[k+"sensor"][1:,:,3])
            for t in np.flatnonzero(changed):
                events.append([seed,t,side[t],shifted[t],c[t,2],data[k+"up"][50*t:50*t+50].min()])
            a,b = [motion(v[k+"poses"])[0] for v in [f,data]]
            for r in e[e.seed==seed].itertuples():
                q = old.loc[seed,r.epoch]
                assert (q.start,q.end,q.side)==(r.start,r.end,r.side)
                z = slice(r.start,r.end)
                p,n = a[z]*r.side,b[z]*r.side
                assert abs(p.sum()-q.signed_yaw)<1e-9 and abs(n.sum()-r.signed_yaw)<1e-9
                paired.append([seed,r.epoch,r.side,p.sum(),n.sum(),int(r.correct)-int(q.correct),
                               onset(p)>0,onset(n)>0,changed[z].sum()])
    pairs = pd.DataFrame(paired,columns="seed epoch side before after change prior_sustained sustained switches".split())
    r = pairs[pairs.epoch>0]
    criteria = [(key,h[key].sum(),n) for key,n in [("upright",16),("upright_pause",15),("recovery",15),
                 ("advance",15),("initial",15),("late",41),("full",4)]]
    criteria += [("correct",(r.after>0).sum(),118),("left",(r[r.side==1].after>0).sum(),55),
                 ("right",(r[r.side==-1].after>0).sum(),60),("speed",h.speed.median()/raw.speed.median(),.9),
                 ("sustained",r.sustained.sum(),98)]
    gates = pd.DataFrame(criteria,columns=["criterion","observed","required"])
    gates["passed"] = gates.observed>=gates.required
    return dict(histories=h,paired=pairs,gates=gates,historical=historical[historical.panel=="A57"].reset_index(drop=True),
                events=pd.DataFrame(events,columns="seed window side shifted peak min_up".split()))


if __name__=="__main__":
    data = load(88,["memory"])
    frames = audit(data)
    np.savez_compressed(BASE+"body.npz",**data)
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv",index=False)
    print(frames["gates"].to_string(index=False))
    print(frames["historical"].to_string(index=False))
    print(frames["paired"].query("epoch>0").groupby(["side","change"]).size())
    print(len(frames["events"]),frames["histories"].speed.median())
    print(frames["histories"].query("not upright"))
