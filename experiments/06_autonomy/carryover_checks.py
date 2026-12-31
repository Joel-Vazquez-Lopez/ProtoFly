"""Reproduce the A91 tables and independently validate branch indexing."""
import numpy as np
from carryover_report import BASE, audit
from transfer_checks import tables
from noisy import schedule


def test_carryover():
    with np.load(BASE+"forks.npz") as f:
        data = dict(f)
    frames = audit(data)
    tables(91,frames)
    d = frames["turns"]
    assert len(frames["requests"])==101 and frames["requests"]["first"].sum()==16
    assert (d[["lf","lm","lh","rf","rm","rh"]].sum(axis=1)==d.contacts).all()
    for r in d.itertuples():
        plan = schedule(r.seed)[:-2]
        origin = next(k for k,(a,z,*_) in enumerate(plan) if a<=r.request<z)
        assert r.epoch==origin+r.lag and 0<=r.lag<=2
        assert r.start==max(plan[r.epoch][0],r.request) and r.end==plan[r.epoch][1]
        k = f"{r.seed}_{r.request}_{r.arm}_"
        walk = data[k+"control"][:,3]
        assert walk[0]
        if r.lag:
            assert r.eligible==(walk[:r.start-r.request].sum()>=2)
        else:
            assert r.contacts==r.velocity==r.position==r.heading==0
        yaw = data[k+"poses"][r.start-r.request:r.end-r.request+1,5]
        dy = np.diff(yaw)
        independent = np.arctan2(np.sin(dy),np.cos(dy)).sum()*r.side
        assert abs(independent-r.after)<1e-9
    p = frames["matched"]
    assert len(p)==len(d.query('eligible and arm=="return"'))
    assert p.return_large.sum()==frames["histories"].large.sum()


def test_relative_motion():
    from relative_motion import analyze
    f = analyze()
    tables(92,f)
    d = f["motion"]
    np.testing.assert_allclose(np.hypot(d.forward,d.lateral),d.relative,atol=1e-10)
    with np.load(BASE+"forks.npz") as archive:
        for r in d.itertuples():
            pair = []
            for name in ("native","return"):
                k = f"{r.seed}_{r.request}_{name}_"
                i = r.start-r.request
                a = archive[k+"poses"][i,5]
                c,s = np.cos(a),np.sin(a)
                pair.append(np.array([[c,s],[-s,c]])@archive[k+"velocity"][i,3:5])
            np.testing.assert_allclose(pair[1]-pair[0],[r.forward,r.lateral],atol=1e-10)
        for r in f["excursion"].itertuples():
            x = archive[f"657003_90_{r.arm}_up"]
            assert sum(x<.8)==r.below_ms and x[r.minimum_ms]==r.minimum
