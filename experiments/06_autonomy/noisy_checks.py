"""A57. Independently validate the causal rules and recompute body measures."""
import numpy as np
import pandas as pd
from noisy_report import BASE,SEEDS,WINDOWS,RULES,audit,schedule,rates,trace
from irregular_body import signals
from command_replay import replay


def test_schedules():
    schedules = set()
    for seed in SEEDS:
        plan = schedule(seed)
        schedules.add(tuple(plan))
        assert 10<=len(plan)<=13 and 24<=plan[0][0]<=31
        assert 3<=plan[-2][0]-plan[-3][1]<=7 and plan[-1][1]<=201
        hz = rates(seed)
        assert hz.shape==(240,2) and hz.min()>=0 and hz.max()<=150
        mask = np.zeros(WINDOWS,dtype=bool)
        for j,(i,k,side,h,l) in enumerate(plan):
            assert side in (-1,1)
            if j<len(plan)-2:
                assert 7<=k-i<=13 and (h,l) in [(90,30),(100,20),(110,10)]
            else:
                assert k-i==10 and (h,l)==(60,40)
            if j and j!=len(plan)-2:
                assert i==plan[j-1][1] and side==-plan[j-1][2]
            mask[i:k] = True
        assert not hz[~mask].any()
    assert len(schedules)==16


def test_replays():
    with np.load(BASE+"body.npz") as f:
        assert len(f.files)==32
        data = dict(f)
    d,e,t,g = audit(data)
    for name,frame in zip(["histories","epochs","windows","gates"],[d,e,t,g]):
        pd.testing.assert_frame_equal(frame,pd.read_csv(BASE+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-10,rtol=1e-10)
    assert len(g)==11 and len(d)==32 and len(t)==3840
    for seed in SEEDS:
        x,target,left,right = signals(seed,BASE,WINDOWS)
        state,last,y = False,0,0.
        walking,turns,resets = [],[0.],[]
        for k,(n,v,l,r) in enumerate(zip(x,target,left,right)):
            prev = x[k-1] if k else 0
            state = n>=4 or (state and max(n,prev)>=2) or (n>=2 and prev>=2)
            walking.append(state)
            if l+r>=1 and abs((l-r)/(l+r))>=.4 and np.sign(l-r)!=last:
                last,y = np.sign(l-r),0.
                resets.append(k)
            for _ in range(500):
                y += .001*(v-y)
            turns.append(y)
        assert resets==t[(t.seed==seed)&t.reset].window.tolist()
        for rule in RULES:
            a = data[f"{seed}_{rule}"]
            np.testing.assert_allclose(a[:,1],turns,atol=1e-10,rtol=0)
            np.testing.assert_array_equal(trace(seed,rule).walking.iloc[1:],walking if rule=="a56" else replay(x))
            theta = np.unwrap(a[:,5])
            heading = (theta[1:]+theta[:-1])/2
            speed = 20*(np.diff(a[:,2])*np.cos(heading)+np.diff(a[:,3])*np.sin(heading))
            s = e[(e.seed==seed)&(e.rule==rule)]
            for row in s.itertuples():
                i,j = row.start,row.end
                np.testing.assert_allclose([row.signed_yaw,row.speed],
                    [row.side*(theta[j]-theta[i]),speed[i:j].mean()],atol=1e-9)
            score = d[(d.seed==seed)&(d.rule==rule)].iloc[0]
            assert score.mean_reversal==(s.signed_yaw.iloc[1:-2]>0).mean()
            assert score.full==all([score.advance,score.upright,score.pause,score.recovery,
                                    (s.signed_yaw.iloc[:-2]>0).all()])
