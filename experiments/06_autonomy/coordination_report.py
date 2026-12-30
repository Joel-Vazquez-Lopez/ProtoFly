"""A56. Paired command, forced-movement and full physical measurements."""
import numpy as np
import pandas as pd
from coordination import BASE,SEEDS,variants,path
from irregular import schedule
from irregular_body import signals,trace


def load():
    return {f"{s}_{n}":pd.read_csv(path(s,n),float_precision="round_trip").to_numpy()
            for s in SEEDS for n,_ in variants(s)}


def motion(a):
    assert np.isfinite(a).all() and a.shape[1]==7
    np.testing.assert_allclose(a[:,0],np.arange(len(a))*.05,rtol=0,atol=1e-8)
    y = np.unwrap(a[:,5])
    delta = np.diff(a[:,2]+1j*a[:,3])
    return np.diff(y),20*(delta*np.exp(-.5j*(y[:-1]+y[1:]))).real,abs(delta)


def audit(data):
    ref = pd.read_csv("docs/phase2-a55-epochs.csv")
    ref = ref[ref.rule=="sensory"].set_index(["seed","start"])
    h = pd.read_csv("docs/phase2-a55-histories.csv")
    h = h[h.rule=="sensory"].set_index("seed")
    with np.load("docs/phase2-a55-body.npz") as f:
        orig = {s:f[f"{s}_sensory"] for s in SEEDS}
    rows,epochs,forced = [],[],[]
    for seed in SEEDS:
        plan = schedule(seed)
        start,end,offset = plan[0][0],plan[-3][1],plan[-1][1]
        x,target,_,_ = signals(seed)
        old = trace(seed,"sensory").walking.to_numpy()[1:]
        old_yaw = motion(orig[seed])[0]
        for name,d in variants(seed):
            a = data[f"{seed}_{name}"]
            assert len(a)==len(d)
            dy,v,l = motion(a)
            np.testing.assert_allclose(a[:,1],orig[seed][:len(a),1],atol=1e-9,rtol=0)
            w = d.walking.to_numpy()[1:]
            if name.startswith("force"):
                i = int(name[5:])
                r = ref.loc[seed,i]
                assert len(w)==r.end and not r.correct and w[i:].all()
                np.testing.assert_array_equal(w[:i],old[:i])
                np.testing.assert_allclose(a[:i+1],orig[seed][:i+1],atol=1e-7,rtol=0)
                angle = r.side*dy[i:].sum()
                assert a[:,6].min()>=.8
                forced.append([seed,i,r.walking,r.signed_yaw,angle,angle>=.05])
                continue
            assert len(w)==140
            for k,n in enumerate(x):
                prior = k>0 and w[k-1]
                previous = x[k-1] if k else 0
                expected = n>=4 or (prior and (n>=2 or previous>=2)) or (n>=2 and previous>=2)
                assert w[k]==expected
            diff = np.flatnonzero(old!=w)
            prefix = diff[0]+1 if len(diff) else len(a)
            np.testing.assert_allclose(a[:prefix],orig[seed][:prefix],atol=1e-7,rtol=0)
            angles = []
            for j,(i,k,side,_,_) in enumerate(plan[:-2]):
                r = ref.loc[seed,i]
                assert r.walking==old[i:k].sum()
                np.testing.assert_allclose(side*old_yaw[i:k].sum(),r.signed_yaw,atol=1e-10)
                angle = side*dy[i:k].sum()
                angles.append(angle)
                z = x[i:k]
                epochs.append([seed,i,k,j>0,side,z.sum(),z.max(),(z>=4).sum(),((z[:-1]>=2)&(z[1:]>=2)).sum(),
                               side*target[i:k].sum(),old[i:k].sum(),w[i:k].sum(),r.signed_yaw,angle])
            pre = v[start-20:start].mean()
            speed = v[start:end].mean()
            upright = a[:,6].min()>=.8
            advance = pre>0 and speed>=max(1.,.5*pre)
            pause = l[offset-10:offset].sum()<=.1*l[start-20:start].sum()
            recovery = pre>0 and v[-20:].mean()>=pre*.5
            stopped = not w[offset-10:offset].any()
            delay = next((k-offset+1 for k in range(offset,140) if w[k]),-1)
            timely = stopped and 1<=delay<=20 and w[start-20:start].sum()>=12
            passed = upright and min(angles)>0 and advance and pause and recovery
            rows.append([seed,x[start-20:start].sum(),x[start:end].mean()*20,(w&~old).sum(),
                         angles[0]>0,np.mean(np.array(angles[1:])>0),speed,upright,advance,pause,recovery,
                         stopped,delay,timely,h.loc[seed,"passed"],passed])
    d = pd.DataFrame(rows,columns="seed air_hz strong_hz extra_windows initial reversal_rate speed upright advance pause recovery stopped delay timely previous passed".split())
    e = pd.DataFrame(epochs,columns="seed start end reversal side spikes peak starts adjacent signed_target old_walk new_walk old_yaw new_yaw".split())
    f = pd.DataFrame(forced,columns="seed start walking original forced rescued".split())
    r = e[e.reversal]
    assert len(r)==40 and len(f)==5
    gates = [("full",d.passed.sum(),12),("reversals",(r.new_yaw>0).sum(),35),
             ("left",(r[r.side==1].new_yaw>0).mean(),.8),("right",(r[r.side==-1].new_yaw>0).mean(),.8),
             ("mean",d.reversal_rate.mean(),.85),("initial",d.initial.sum(),15),("upright",d.upright.sum(),16),
             ("pause",d.pause.sum(),15),("recovery",d.recovery.sum(),15),("timely",d.timely.sum(),15),
             ("speed_ratio",d.speed.median()/h.strong_speed.median(),.9)]
    g = pd.DataFrame(gates,columns="criterion observed required".split())
    g["passed"] = g.observed>=g.required
    return d,e,f,g


if __name__=="__main__":
    data = load()
    d,e,f,g = audit(data)
    for name,frame in zip(["histories","epochs","forced","gates"],[d,e,f,g]):
        frame.to_csv(BASE+name+".csv",index=False)
    np.savez_compressed(BASE+"body.npz",**data)
    print(g.to_string(index=False))
    print(f.round(3).to_string(index=False))
    print(e[e.reversal&((e.old_yaw<=0)|(e.new_yaw<=0))].round(3).to_string(index=False))
    print(d.round(3).to_string(index=False))
    print(d[["air_hz","strong_hz","speed"]].median())
    print((e[e.reversal].new_yaw>=.05).sum())
