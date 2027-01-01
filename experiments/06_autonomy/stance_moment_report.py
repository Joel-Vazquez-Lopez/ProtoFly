"""A113. Split the exact lateral ground moment into paired physical terms."""
import numpy as np
import pandas as pd
from stance_moment import BASE, path, SEEDS
from leg_asymmetry_report import check, correlations, schedule

CENTRES = {"weighted":4,"mean":3}
TERMS = ["force","location","unmatched","residual","force_minus_location","other","total"]


def verify(seed,h,f,old):
    assert all(np.isfinite(v).all() for v in f.values())
    errs,minimum,count = [],1.,0
    for i,z,*_ in schedule(seed)[1:-2]:
        key = f"{i}_"
        for label in ("poses","control","sent","up"):
            check(f[key+label],old[f"{seed}_{key}{label}"])
        minimum = min(minimum,f[key+"up"].min())
        assert not f[key+"sent"][500:].any()
        a = f[key+"stance"]
        ref = old[f"{seed}_{key}trace"][:,[0,3],:][:,:,[11,13,17]]
        check(f[key+"trace"],ref)
        assert a.shape==(10*len(ref),2,7)
        if not len(ref):
            continue
        assert np.all(a[:,:,0]>=0) and not a[a[:,:,0]==0,1:5].any()
        def bins(x):
            return x.reshape(-1,10,2).mean(1)
        check(bins(a[:,:,0]>0),ref[:,:,0])
        check(bins(a[:,:,1]+a[:,:,5])*[1,-1],ref[:,:,1])
        check(bins(a[:,:,2]+a[:,:,6]),ref[:,:,2])
        errs.append(f[key+"checks"])
        count += len(a)
    err = np.array(errs)
    ratio = err[:,0].sum()/err[:,1].sum()
    assert ratio<=.01 and minimum>=.8
    return [seed,h,len(errs),count,minimum,ratio,err[:,3].max()]


def split(n,h,idx):
    shared = (n[:,:,0]>0)&(h[:,:,0]>0)
    fn,fh = n[:,:,1],h[:,:,1]
    xn,xh = n[:,:,idx],h[:,:,idx]
    force = np.where(shared,-(fh-fn)*(xh+xn)/2,0.)
    location = np.where(shared,-(xh-xn)*(fh+fn)/2,0.)
    moment = h[:,:,2]-n[:,:,2]
    unmatched = np.where(shared,0.,moment)
    residual = np.where(shared,(h[:,:,2]+xh*fh)-(n[:,:,2]+xn*fn),0.)
    other = h[:,:,6]-n[:,:,6]
    total = moment+other
    check(force+location+unmatched+residual+other,total,1e-9)
    return np.stack([force,location,unmatched,residual,force-location,other,total],axis=2)


def measure(seed,n,h,prior):
    rows,contacts = [],[]
    for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
        key = f"{i}_"
        c = n[key+"control"]
        check(c[:,0],h[key+"control"][:,0])
        np.testing.assert_array_equal(c[:,3],h[key+"control"][:,3])
        active = np.flatnonzero(c[:,3])
        if len(active)<2:
            assert (seed,j) not in prior.index
            continue
        start = active[0]+1
        walk = np.repeat(c[start:,3].astype(bool),500)
        r = prior.loc[(seed,j)]
        assert side==r.side and len(walk)==10*r.ms and walk.sum()==10*r.walking_ms
        a,b = n[key+"stance"],h[key+"stance"]
        for d,yaw in [(n,r.N),(h,r.H)]:
            check(-np.diff(np.unwrap(d[key+"poses"][start:,5])).sum(),yaw)
        for centre,idx in CENTRES.items():
            terms = split(a,b,idx)
            labels = [seed,j,side,int(r.phase),r.gap,centre]
            for k,leg in enumerate(("LF","RF")):
                on,oh = a[:,k,0]>0,b[:,k,0]>0
                common = on&oh
                means = terms[common,k].mean(0) if common.any() else np.full(len(TERMS),np.nan)
                def avg(x):
                    return x[common].mean() if common.any() else np.nan
                contacts.append([*labels,leg,len(walk),common.sum(),(on&~oh).sum(),(oh&~on).sum(),
                                 avg(a[:,k,1]),avg(b[:,k,1]),avg(a[:,k,idx]),avg(b[:,k,idx]),
                                 terms[:,k,2][on&~oh].sum()/len(walk),terms[:,k,2][oh&~on].sum()/len(walk),*means])
            for name,portion in [("whole",slice(None)),("early",slice(0,500)),("later",slice(500,None)),
                                 ("walk",walk),("pause",~walk)]:
                x = terms[portion]
                if not len(x):
                    continue
                avg = x.mean(axis=0)
                for leg,v in zip(["LF","RF","pair"],[avg[0],avg[1],avg.sum(0)]):
                    rows.append([*labels,name,leg,len(x),*v])
    return rows,contacts


def load(archived):
    data = {s:{} for s in SEEDS}
    for h in "NH":
        if archived:
            with np.load(BASE+h+".npz") as f:
                for key in f.files:
                    s,k = key.split("_",1)
                    data[int(s)].setdefault(h,{})[k] = f[key]
        else:
            for s in SEEDS:
                with np.load(path(113,s,h)) as f:
                    data[s][h] = dict(f)
    return data


def score(g,draws):
    groups = [np.flatnonzero(g.seed==s) for s in SEEDS]
    x = g[TERMS].to_numpy()
    samples = [np.median(x[np.concatenate([groups[k] for k in draw])],axis=0) for draw in draws]
    lo,hi = np.percentile(samples,[2.5,97.5],axis=0)
    out = pd.DataFrame(dict(centre=g.centre.iloc[0],term=TERMS,low=lo,high=hi))
    def stats(d):
        a = d[TERMS].to_numpy()
        return np.median(a,axis=0),correlations(a,d.gap.to_numpy())
    out["median"],out["rho"] = stats(g)
    med,rho = [],[]
    for name,d in [("left",g[g.side==1]),("right",g[g.side==-1]),
                   ("phase0",g[g.phase==0]),("phase1",g[g.phase==1])]:
        out[name],out[name+"_rho"] = stats(d)
        med.append(out[name])
        rho.append(out[name+"_rho"])
    histories = []
    for s,ix in zip(SEEDS,groups):
        m,r = stats(g.iloc[ix])
        histories.append(pd.DataFrame(dict(seed=s,centre=g.centre.iloc[0],term=TERMS,median=m,rho=r)))
    hist = pd.concat(histories,ignore_index=True)
    for col,name in [("median","positive"),("rho","positive_rho")]:
        values = hist[col].to_numpy().reshape(len(groups),-1)
        out[name] = (values>0).sum(0)
        if col=="median":
            out["negative"] = (values<0).sum(0)
    out["recurs_right"] = (out["median"]>=.01)&(lo>0)&(out.positive>=12)&np.all(np.array(med)>0,0)
    out["recurs_left"] = (out["median"]<=-.01)&(hi<0)&(out.negative>=12)&np.all(np.array(med)<0,0)
    out["tracks"] = (out.rho>=.3)&(out.positive_rho>=12)&np.all(np.array(rho)>0,0)
    return out,hist


def analyze(data):
    checks,rows,feet = [],[],[]
    for h in "NH":
        with np.load(f"docs/phase2-a110-{h}.npz") as old:
            for s in SEEDS:
                checks.append(verify(s,h,data[s][h],old))
    validation = pd.DataFrame(checks,columns="seed history turns ticks min_up relative max_force_error".split())
    prior = pd.read_csv("docs/phase2-a110-turns.csv").set_index(["seed","epoch"])
    assert len(prior)==129 and sum(len(schedule(s)[1:-2]) for s in SEEDS)==135
    for s,d in data.items():
        a,b = measure(s,d["N"],d["H"],prior)
        rows.extend(a)
        feet.extend(b)
    labels = "seed epoch side phase gap centre".split()
    turns = pd.DataFrame(rows,columns=labels+["period","leg","ticks"]+TERMS)
    contacts = pd.DataFrame(feet,columns=labels+
        "leg ticks shared N_only H_only N_force H_force N_x H_x N_unmatched H_unmatched".split()+TERMS)
    context = pd.read_csv("docs/phase2-a110-pairs.csv").query('period=="whole"')
    ref = context.query('pair=="front"').set_index(["seed","epoch"])
    draws = np.random.default_rng(713000).integers(16,size=(10000,16))
    gates,histories = [],[]
    for _,g in turns.query('period=="whole" and leg=="pair"').groupby("centre"):
        indexed = g.set_index(["seed","epoch"])
        assert indexed.index.equals(prior.index)
        check(g.total.to_numpy(),ref.loc[indexed.index,"minus_xFy"].to_numpy())
        gate,hist = score(g,draws)
        gates.append(gate)
        histories.append(hist)
    by = turns.groupby(["centre","period","leg"])
    summary = by[TERMS].median().assign(turns=by.size()).reset_index()
    return dict(validation=validation,turns=turns,contacts=contacts,summary=summary,
                gates=pd.concat(gates,ignore_index=True),histories=pd.concat(histories,ignore_index=True))


if __name__=="__main__":
    data = load(False)
    frames = analyze(data)
    for h in "NH":
        np.savez_compressed(BASE+h+".npz",**{f"{s}_{k}":v for s in SEEDS for k,v in data[s][h].items()})
    for key,d in frames.items():
        d.to_csv(BASE+key+".csv",index=False)
    print(frames["gates"].round(5).to_string(index=False))
