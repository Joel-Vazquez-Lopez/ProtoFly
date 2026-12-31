"""A58. Mechanical sensitivity and early/late error accounting."""
import numpy as np
import pandas as pd
from stability import FALL,BASE,DETAIL,jobs,selected,path
from noisy_body import trace,RULES
from noisy import SEEDS,schedule
from irregular_body import signals
from noisy import BASE as INPUT,WINDOWS

STAGES = ["no_walk","target","walking_target","filter","body"]
UNSTABLE = [657008,657014]


def load():
    data = {}
    for name,_,_ in jobs():
        with np.load(path(name)) as f:
            data[name] = f["poses"]
            if len(f["detail"]):
                data["detail_"+name] = f["detail"]
    for s in SEEDS:
        with np.load(path(s)) as f:
            for i,a in f.items():
                data[f"{s}_{i}"] = a
    return data


def first(t,up,limit):
    bad = np.flatnonzero(up<limit)
    return t[bad[0]] if len(bad) else np.nan


def check(a,n):
    assert a.shape==(n+1,7) and np.isfinite(a).all()
    np.testing.assert_allclose(a[:,0],np.arange(n+1)*.05,atol=1e-8,rtol=0)


def fall(data,ref):
    rows = []
    for name,d,k in jobs():
        a = data[name]
        check(a,240)
        if name in RULES:
            np.testing.assert_allclose(a,ref[f"{FALL}_{name}"],atol=1e-7,rtol=0)
            detail = data["detail_"+name]
            assert detail.shape==(2000,len(DETAIL)) and np.isfinite(detail).all()
            np.testing.assert_allclose(detail[49::50][:,[0,1,2,3,8,10]],a[1:41][:,[0,2,3,4,6,1]],atol=1e-8)
        else:
            np.testing.assert_allclose(a[:k+1],ref[f"{FALL}_a56"][:k+1],atol=1e-7,rtol=0)
        state = 0.
        for r in d.iloc[1:].itertuples():
            if r.clear_turn:
                state = 0.
            state = r.target+(state-r.target)*.999**500
            assert abs(a[r.step,1]-state)<1e-9
        up = a[:,6]
        rows.append([name,k*.05,first(a[:,0],up,.8),first(a[:,0],up,0),min(up),up[-1],min(up)>=.8,min(up)>=0])
    return pd.DataFrame(rows,columns="mode prefix_s unstable_s inverted_s min_up end_up stable nonnegative".split())


def epochs(data,ref):
    original = pd.read_csv(INPUT+"epochs.csv").set_index(["seed","rule","start"])
    rows = []
    for seed in SEEDS:
        x,_,_,_ = signals(seed,INPUT,WINDOWS)
        for rule in RULES:
            d = trace(seed,rule)
            a = ref[f"{seed}_{rule}"]
            target = d.target.to_numpy()[1:]
            walking = d.walking.to_numpy()[1:]
            reset = d.clear_turn.to_numpy()[1:]
            initial = np.where(reset,0,a[:-1,1])
            mean = target+(initial-target)*np.mean(.999**np.arange(1,501))
            for j,(i,k,side,h,l) in enumerate(schedule(seed)[1:-2]):
                r = original.loc[seed,rule,i]
                angle = side*np.diff(np.unwrap(a[:,5]))[i:k].sum()
                np.testing.assert_allclose(angle,r.signed_yaw,atol=1e-10)
                assert (angle>0)==r.correct
                if (i,k,side,h,l) not in selected(seed):
                    continue
                period = "early" if j<3 else "late"
                w = walking[i:k]
                raw = side*target[i:k].sum()
                active = side*target[i:k][w].sum()
                filtered = side*mean[i:k][w].sum()
                loss = "ok"
                if angle<=0:
                    loss = ("no_walk" if not w.any() else "target" if raw<=1e-10 else
                            "walking_target" if active<=1e-10 else "filter" if filtered<=1e-10 else "body")
                fresh,up = np.nan,np.nan
                if rule=="a56":
                    b = data[f"{seed}_{i}"]
                    check(b,k-i)
                    np.testing.assert_allclose(b[:,1],a[i:k+1,1],rtol=0,atol=1e-9)
                    fresh = side*np.diff(np.unwrap(b[:,5])).sum()
                    up = min(b[:,6])
                lag = np.flatnonzero(reset[i:k])
                rows.append([seed,rule,period,i,k,side,w.mean(),20*x[i:k].mean(),lag[0] if len(lag) else np.nan,
                             raw,active,filtered,angle,loss,fresh,up])
    return pd.DataFrame(rows,columns=("seed rule period start end side walk_fraction forward_hz delay_windows "
                    "target walking_target filter yaw stage fresh_yaw fresh_up").split())


def compare(e):
    results,paired,gates = [],[],[]
    for panel in ["all","stable"]:
        for rule in RULES:
            d = e[e.rule==rule]
            if panel=="stable":
                d = d[~d.seed.isin(UNSTABLE)]
            counts = []
            for period in ["early","late"]:
                p = d[d.period==period]
                misses = p.yaw<=0
                tally = [int((p.stage==s).sum()) for s in STAGES]
                assert sum(tally)==misses.sum() and p.delay_windows.notna().all()
                base = [panel,rule,period,len(p),sum(p.side==1),p.walk_fraction.mean(),p.forward_hz.mean(),
                        p.delay_windows.mean()*50,misses.sum(),*tally]
                extra = [np.nan]*4
                if rule=="a56":
                    extra = [(p.fresh_yaw<=0).sum(),(misses&(p.fresh_yaw>0)).sum(),
                             (~misses&(p.fresh_yaw<=0)).sum(),(p.fresh_up<.8).sum()]
                results.append(base+extra)
                counts.append((misses.sum(),np.array(tally),*extra))
            diff = d.assign(hit=d.yaw>0).groupby(["seed","period"]).hit.sum().unstack()
            for s,row in diff.iterrows():
                paired.append([panel,rule,s,row.early,row.late,row.late-row.early])
            if rule=="a56":
                early,late = counts
                gap = late[0]-early[0]
                fresh_gap = late[2]-early[2]
                for stage,n in zip(STAGES,late[1]-early[1]):
                    gates.append([panel,stage,gap,n,n>=3 and n>=gap*.5])
                gates.append([panel,"fresh_body",gap,gap-fresh_gap,gap>0 and fresh_gap<=gap*.5 and
                              late[3]>=late[0]*.5 and late[2]<late[0]])
    return (pd.DataFrame(results,columns=("panel rule period n left mean_walk mean_hz mean_delay_ms misses "
            +" ".join(STAGES)+" fresh_misses rescued lost fresh_unstable").split()),
            pd.DataFrame(paired,columns="panel rule seed early_correct late_correct change".split()),
            pd.DataFrame(gates,columns="panel test error_increase contribution passed".split()))


def audit(data):
    with np.load(INPUT+"body.npz") as f:
        ref = dict(f)
    controls = fall(data,ref)
    e = epochs(data,ref)
    return controls,e,*compare(e)


if __name__=="__main__":
    data = load()
    tables = audit(data)
    for name,frame in zip(["controls","epochs","comparison","paired","criteria"],tables):
        frame.to_csv(BASE+name+".csv",index=False)
    for rule in RULES:
        pd.DataFrame(data["detail_"+rule],columns=DETAIL).to_csv(BASE+rule+"-detail.csv",index=False)
    np.savez_compressed(BASE+"body.npz",**data)
    for frame in [tables[0],tables[2],tables[4]]:
        print(frame.round(4).to_string(index=False))
