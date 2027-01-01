"""A110. Matched left-right geometry, forces and yaw with clustered screening."""
import numpy as np
import pandas as pd
from leg_asymmetry import BASE, FIELDS, GEOMETRY, JOINTS, LEGS, MIRROR, SEEDS, path
from noisy import schedule

PAIRS = ["front","middle","hind"]
TESTS = FIELDS[:16]
THRESHOLDS = dict(zip(TESTS,[.02]*11+[.05]*4+[.02]))


def check(x,y,tol=1e-7):
    np.testing.assert_allclose(x,y,atol=tol,rtol=0,equal_nan=False)


def reference():
    return pd.read_csv("docs/phase2-a109-turns.csv").query('arm=="native"').set_index(["seed","epoch"])


def verify(seed,data,archive,prior):
    mapping = pd.read_csv("docs/phase2-a96-mapping.csv").set_index(["leg","joint"])
    ids = [[mapping.loc[(leg,j),"qpos"] for j in JOINTS] for leg in LEGS]
    validation,turns = [],[]
    for h in "NH":
        f = data[h]
        assert all(np.isfinite(v).all() for v in f.values()) and f["weight"]>0
        np.testing.assert_array_equal(f["addr"],ids)
        errors = []
        low = 1.
        for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
            t = f[f"{i}_trace"]
            p,c,u,s = [f[f"{i}_{key}"] for key in ("poses","control","up","sent")]
            for key,x in zip(("poses","control","up","sent"),(p,c,u,s)):
                check(x,archive[f"{seed}_{i}_{h}_native_{key}"])
            check(c[:,0],data["N"][f"{i}_control"][:,0])
            np.testing.assert_array_equal(c[:,3],data["N"][f"{i}_control"][:,3])
            assert not s[500:].any()
            low = min(low,u.min())
            active = np.flatnonzero(c[:,3])
            if len(active)<2:
                assert not len(t) and (seed,j) not in prior.index
                continue
            start = active[0]+1
            r = prior.loc[(seed,j)]
            assert r.side==side and start*50==r.start_ms
            assert t.shape==((z-i-start)*50,6,len(FIELDS))
            assert t[:,:,11].min()>=0 and t[:,:,11].max()<=1
            check(t[:,:,15],t[:,:,16:].sum(2),1e-10)
            # mjSTATE_INTEGRATION starts with time, then qpos.
            state = archive[f"{seed}_{i}_{h}_state"]
            check(t[0,:,:7],state[1+f["addr"]])
            yaw = -np.diff(np.unwrap(p[start:,5])).sum()
            check(yaw,r[h])
            errors.append(f[f"{i}_checks"])
            if h=="H":
                phase = int(round(c[start-1,0]/.05))%2
                turns.append([seed,j,side,phase,len(t),int(c[start:,3].sum()*50),r.N,r.H,r.gap])
        errors = np.array(errors)
        err,gross,other = errors[:,:3].sum(0)
        assert low>=.8 and gross>0 and err/gross<=.01
        validation.append([seed,h,len(errors),low,errors[:,3].max(),err,gross,err/gross,other])
    return validation,turns


def measure(seed,data):
    legs,pairs = [],[]
    for j,(i,*_) in enumerate(schedule(seed)[1:-2],1):
        n,h = [data[arm][f"{i}_trace"] for arm in "NH"]
        if not len(n):
            continue
        for period,portion in [("start",slice(0,1)),("early",slice(0,50)),
                               ("later",slice(50,None)),("whole",slice(None))]:
            if not len(n[portion]):
                continue
            x,y = n[portion].mean(0),h[portion].mean(0)
            if period=="start":
                x[:,11:] = np.nan
                y[:,11:] = np.nan
            for arm,values in [("N",x),("H",y)]:
                for leg,v in zip(LEGS,values):
                    legs.append([seed,j,period,arm,leg,*v])
            diff = (y[:3]-MIRROR*y[3:])-(x[:3]-MIRROR*x[3:])
            for name,v in zip(PAIRS,diff):
                pairs.append([seed,j,period,name,*v])
    return legs,pairs


def ranks(x):
    a = pd.DataFrame(x).rank(method="average").to_numpy()
    a -= a.mean(0)
    norm = np.linalg.norm(a,axis=0)
    return np.divide(a,norm,out=np.full_like(a,np.nan),where=norm>0)


def correlations(x,y):
    return ranks(x).T@ranks(y)[:,0]


def adjusted(x,y,seeds):
    a,b = ranks(x),ranks(y)[:,0]
    groups = np.array([np.sum(a[seeds==s]*b[seeds==s,None],axis=0) for s in np.unique(seeds)])
    flips = np.random.default_rng(710000).choice([-1.,1.],size=(10000,len(groups)))
    null = np.nanmax(abs(flips@groups),axis=1)
    rho = a.T@b
    return np.array([(1+(null>=abs(v)-1e-14).sum())/10001 if np.isfinite(v) else np.nan for v in rho])


def screen(turns,pairs):
    index = turns.set_index(["seed","epoch"]).index
    def matrix(period,fields):
        frame = pairs[pairs.period==period].set_index(["seed","epoch","pair"])
        return np.column_stack([frame.xs(pair,level="pair").reindex(index)[fields].to_numpy() for pair in PAIRS])
    x = matrix("whole",TESTS)
    y = turns.gap.to_numpy()
    seeds = turns.seed.to_numpy()
    keys = [(p,f) for p in PAIRS for f in TESTS]
    assert x.shape==(129,48) and np.isfinite(x).all()
    med,rho = np.median(x,axis=0),correlations(x,y)
    sign = np.sign(med)
    table = pd.DataFrame(keys,columns=["pair","measure"])
    table["median"],table["threshold"] = med,table.measure.map(THRESHOLDS)
    table["rho"],table["oriented_rho"] = rho,rho*sign
    table["adjusted_p"] = adjusted(x,y,seeds)
    consistent = abs(med)>=table.threshold.to_numpy()
    tracks = (sign*rho>=.30)&(table.adjusted_p.to_numpy()<=.05)
    for period in ("early","later"):
        values = np.nanmedian(matrix(period,TESTS),axis=0)
        table[period] = values
        consistent &= values*sign>0
    for name,mask in [("left",turns.side==1),("right",turns.side==-1),
                      ("phase0",turns.phase==0),("phase1",turns.phase==1)]:
        a,b = np.median(x[mask],axis=0),correlations(x[mask],y[mask])
        table[name] = a
        table[name+"_rho"] = b
        consistent &= a*sign>0
        tracks &= b*sign>0
    history = []
    pos,assoc = np.zeros(48,int),np.zeros(48,int)
    for seed in SEEDS:
        mask = seeds==seed
        a,b = np.median(x[mask],axis=0),correlations(x[mask],y[mask])
        pos += a*sign>0
        assoc += b*sign>0
        history.extend([seed,p,f,m,r] for (p,f),m,r in zip(keys,a,b))
    table["sign_histories"],table["rho_histories"] = pos,assoc
    table["consistent"] = consistent&(pos>=12)
    table["tracks"] = tracks&(assoc>=12)
    table["lead"] = table.consistent&table.tracks
    linked = []
    for pair,g in table.groupby("pair"):
        geometry = g[g.measure.isin(GEOMETRY)&g.lead].measure.tolist()
        force = g[g.measure.isin(["Fx","Fout","Fz","moment"])&g.lead].measure.tolist()
        moment = g.loc[g.measure=="moment","median"].item()
        linked.append([pair,len(geometry),len(force),moment,bool(geometry and force and moment>0)])
    start = matrix("start",GEOMETRY)
    checkpoint = pd.DataFrame([(p,k) for p in PAIRS for k in GEOMETRY],columns=["pair","measure"])
    checkpoint["median"] = np.median(start,axis=0)
    checkpoint["rho"] = correlations(start,y)
    for name,mask in [("left",turns.side==1),("right",turns.side==-1),
                      ("phase0",turns.phase==0),("phase1",turns.phase==1)]:
        checkpoint[name+"_rho"] = correlations(start[mask],y[mask])
    return dict(screen=table,checkpoint=checkpoint,
                histories=pd.DataFrame(history,columns="seed pair measure median rho".split()),
                linked=pd.DataFrame(linked,columns="pair geometry_leads force_leads moment linked".split()))


def analyze(data):
    validation,turns,legs,pairs = [],[],[],[]
    prior = reference()
    with np.load("docs/phase2-a109-body.npz") as archive:
        for seed in SEEDS:
            v,t = verify(seed,data[seed],archive,prior)
            validation.extend(v)
            turns.extend(t)
    for seed in SEEDS:
        a,b = measure(seed,data[seed])
        legs.extend(a)
        pairs.extend(b)
    t = pd.DataFrame(turns,columns="seed epoch side phase ms walking_ms N H gap".split())
    p = pd.DataFrame(pairs,columns=["seed","epoch","period","pair",*FIELDS])
    l = pd.DataFrame(legs,columns=["seed","epoch","period","history","leg",*FIELDS])
    v = pd.DataFrame(validation,columns="seed history turns min_up max_force_error error gross nonleg relative".split())
    return dict(turns=t,validation=v,legs=l,pairs=p,
                medians=l.groupby(["period","history","leg"])[FIELDS].median().reset_index(),
                **screen(t,p))


def load(archived):
    data = {s:{} for s in SEEDS}
    for arm in "NH":
        if archived:
            with np.load(BASE+arm+".npz") as f:
                for key in f.files:
                    s,k = key.split("_",1)
                    data[int(s)].setdefault(arm,{})[k] = f[key]
        else:
            for s in SEEDS:
                with np.load(path(110,s,arm)) as f:
                    data[s][arm] = dict(f)
    return data


if __name__=="__main__":
    data = load(False)
    frames = analyze(data)
    for arm in "NH":
        np.savez_compressed(BASE+arm+".npz",**{f"{s}_{k}":v for s in SEEDS for k,v in data[s][arm].items()})
    for key,d in frames.items():
        d.to_csv(BASE+key+".csv",index=False)
    print(frames["linked"].to_string(index=False))
    print(frames["screen"].query("consistent or tracks").to_string(index=False))
    print(frames["turns"].groupby(["phase","side"]).size())
