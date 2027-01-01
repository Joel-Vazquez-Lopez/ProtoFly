"""A115 analytic, streaming and published replay checks."""
import numpy as np
from shared_load import SharedLoad
from shared_load_report import analyze, reconstruct, check
from transfer_checks import tables


def test_cancellation_and_contact():
    t = np.zeros((5,12))
    t[0,0],t[0,6] = 1,.2
    t[1,3],t[1,7] = 1,-.2
    t[2,[0,3,6,7]] = [1,1,.2,-.2]
    local,shared,valid,both = reconstruct(t,np.ones(5,bool))
    check(local,[[0,0],[.02,0],[0,-.02],[.02,-.02],[0,0]])
    check(shared,[[0,0],[.02,0],[0,0],[0,0],[0,0]])
    assert both.tolist()==[False,False,True,True,True]


def test_half_cycle_and_pause():
    t = np.zeros((56,12))
    t[0,[0,6]] = [1,.2]
    t[1:,[3,7]] = [1,-.1]
    walk = np.ones(56,bool)
    walk[52] = False
    shared = reconstruct(t,walk)[1]
    check(shared[50:55,1],[.005,-.01,0,0,-.01])


def test_streaming_matches_prefix_sums():
    rng = np.random.default_rng(115)
    obj = SharedLoad.__new__(SharedLoad)
    obj.legs,obj.weight,obj.sign = [0,3],1.,np.array([1,1,1,-1,-1,-1])
    obj.walk = np.ones(300,bool)
    obj.walk[120:150] = False
    t = rng.normal(size=(300,12))
    t[:,[0,3]] = rng.integers(2,size=(300,2))
    obj.trace = np.zeros((300,6,19))
    obj.trace[:,[0,3],11] = t[:,[0,3]]*10
    obj.trace[:,[0,3],13] = t[:,6:8]*[10,-10]
    local,shared,valid,_ = reconstruct(t,obj.walk)
    for obj.arm,expected in [("local",local),("shared",shared)]:
        actual = np.zeros_like(expected)
        for ms in range(1,len(t)):
            if obj.walk[ms] and obj.walk[ms-1]:
                actual[ms] = np.clip(np.asarray(obj.forces(ms))*.1,-.03,.03)*valid[ms]
        check(actual,expected,1e-12)


def test_archive():
    frames = analyze(True)
    tables(115,frames)
    assert len(frames["turns"])==3*(129*2+135)
    p = frames["pairs"]
    assert (frames["details"].changed<=frames["details"].bilateral).all()
    for col in ["yaw","lateral"]:
        d = p.pivot(index=["seed","epoch"],columns="arm",values=col)
        key = "advantage" if col=="yaw" else "torque_adv"
        check((d.shared-d.local).median(),frames["coordination"][key].iloc[0])
