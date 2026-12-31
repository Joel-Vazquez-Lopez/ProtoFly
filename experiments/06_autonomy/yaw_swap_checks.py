"""Recompute the A95 and A96 reports without running physics."""
import numpy as np
from transfer_checks import tables
from yaw_swap_report import audit, BASE
from leg_context import analyze, LEGS
from noisy import schedule


def test_swaps():
    with np.load(BASE+"forks.npz") as f:
        data = dict(f)
    frames = audit(data)
    tables(95,frames)
    turns = frames["turns"]
    assert len(turns)==336 and len(turns.drop_duplicates(["seed","epoch"]))==110
    with np.load("docs/phase2-a93-forks.npz") as ref:
        for r in turns.itertuples():
            i = schedule(r.seed)[r.epoch][0]
            key = f"{r.seed}_{r.request}_{i}_{r.history}_"
            for field in ("integration","contacts","controller","sham_qvel","sham_qpos"):
                np.testing.assert_array_equal(data[key+field],ref[key+field])
            k = key+"swap_"
            points = data[k+"points"]
            arm = points[:,2:5]-data[k+"centre"]
            expected = abs(r.rate_after-r.rate_before)*np.hypot(arm[:,0],arm[:,1])
            measured = np.linalg.norm(points[:,8:]-points[:,5:8],axis=1)
            np.testing.assert_allclose(measured,expected,rtol=0,atol=1e-8)
            for name,value in [("sham",r.sham),("swap",r.swap)]:
                dy = np.diff(data[key+name+"_poses"][:,5])
                assert abs(r.side*np.arctan2(np.sin(dy),np.cos(dy)).sum()-value)<1e-9
            assert r.closed==(r.stable and abs(r.swap-r.donor)<=abs(r.sham-r.donor)/2)


def test_leg_context():
    f = analyze()
    tables(96,f)
    d = f["legs"]
    assert len(d)==168*6 and len(f["summary"])==24
    assert (d.groupby(["seed","request","epoch"]).leg.nunique()==6).all()
    assert set(d.leg)==set(LEGS)
    assert (d.contact==(d.native_contact!=d.returned_contact)).all()
    assert (d.velocity.notna()==(d.native_contact&d.returned_contact)).all()
    for r in f["summary"].itertuples():
        assert r.passed==bool(r.informative>=10 and 4*r.positive>=3*r.informative
                              and r.unique_n>=8 and 4*r.unique_positive>=3*r.unique_n
                              and r.large>r.small and min(r.next_gap,r.second_gap,r.left_gap,r.right_gap)>0)


def test_specificity():
    from leg_specificity import analyze as matched
    f = matched()
    tables(97,f)
    source = f["inputs"].set_index(["seed","epoch","request"],verify_integrity=True)
    for name,pairs in f["matches"].groupby("sample"):
        used = set()
        for r in pairs.itertuples():
            assert r.large_epoch!=r.small_epoch
            a = (r.seed,r.large_epoch,r.large_request)
            b = (r.seed,r.small_epoch,r.small_request)
            assert a not in used and b not in used
            used.update([a,b])
            x,y = source.loc[a],source.loc[b]
            assert x.walking==y.walking==r.walking and x.large and not y.large
            assert .5<=max(x.other,1e-8)/max(y.other,1e-8)<=2
            assert abs(x.rf-y.rf-r.difference)<1e-12
        if name=="unique":
            assert len({k[:2] for k in used})==len(used)
