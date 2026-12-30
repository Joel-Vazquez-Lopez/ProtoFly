"""A55 independent turn integration, schedule validation and physical recount."""
import numpy as np
import pandas as pd
from irregular_report import audit,BASE,SEEDS,RULES,signals,schedule


def test_schedules():
    schedules = set()
    for seed in SEEDS:
        plan = schedule(seed)
        schedules.add(tuple(plan))
        assert 5<=len(plan)<=6 and 20<=plan[0][0]<=27
        assert 3<=plan[-2][0]-plan[-3][1]<=6 and plan[-1][1]<=101
        for j,(i,k,side,h,l) in enumerate(plan):
            assert side in (-1,1)
            if j<len(plan)-2:
                assert 8<=k-i<=12 and (h,l) in [(90,30),(100,20),(110,10)]
            else:
                assert k-i==10 and (h,l)==(60,40)
            if j and j!=len(plan)-2:
                assert i==plan[j-1][1] and side==-plan[j-1][2]
    assert len(schedules)==16


def test_archive():
    with np.load(BASE+"body.npz") as f:
        assert len(f.files)==32
        data = dict(f)
    d,e,t,g = audit(data)
    for name,frame in zip(["histories","epochs","events","gates"],[d,e,t,g]):
        pd.testing.assert_frame_equal(frame,pd.read_csv(BASE+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-10,rtol=1e-10)
    assert len(g)==12 and len(d)==32
    for seed in SEEDS:
        _,target,left,right = signals(seed)
        for rule in RULES:
            a = data[f"{seed}_{rule}"]
            y,last = 0.,0
            triggers = []
            for k,(x,l,r) in enumerate(zip(target,left,right)):
                if rule=="sensory" and l+r>=1 and abs((l-r)/(l+r))>=.4 and np.sign(l-r)!=last:
                    triggers.append(k)
                    last = np.sign(l-r)
                    y = 0.
                for _ in range(500):
                    y += .001*(x-y)
                assert abs(y-a[k+1,1])<1e-10
            if rule=="sensory":
                assert triggers==t[(t.seed==seed)&t.triggered].window.tolist()
            theta = np.angle(np.exp(1j*np.diff(a[:,5])))
            delta = np.diff(a[:,2]+1j*a[:,3])
            speed = (20*delta*np.exp(-1j*(a[:-1,5]+theta/2))).real
            s = e[(e.seed==seed)&(e.rule==rule)]
            for row in s.itertuples():
                window = slice(row.start,row.end)
                np.testing.assert_allclose([row.signed_yaw,row.speed],
                    [row.side*theta[window].sum(),speed[window].mean()],atol=1e-9)
            score = d[(d.seed==seed)&(d.rule==rule)].iloc[0]
            assert score.reversal_rate==(s.signed_yaw.iloc[1:-2]>0).mean()
            assert score.passed==all([score.advance,score.upright,score.pause,score.recovery,
                                      (s.signed_yaw.iloc[:-2]>0).all()])
