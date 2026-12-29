"""Public A15–A26 analyses and calibration invariants."""
import numpy as np
import pandas as pd
import pytest
import late_routes
import persistence
import internal
import external
import common
import calibrate
import fresh
import physical
import trim
import feedback
import validation
import final_body
from protofly.agents.steering_calibration import SteeringCalibration, FeedbackCalibration


def compare(frame,name):
    pd.testing.assert_frame_equal(frame,pd.read_csv(f"docs/phase2-a{name}.csv"),
                                  check_dtype=False,check_exact=False,atol=1e-8,rtol=1e-10)


def test_late_routes():
    for number,module in [(15,late_routes),(17,internal),(19,common)]:
        compare(module.audit(),f"{number}-summary")


def test_inputs():
    for suffix,d in zip(["summary","rank","internal"],persistence.audit()):
        compare(d,"16-"+suffix)
    for suffix,d in zip(["ratios","rank"],external.audit()):
        compare(d,"18-"+suffix)


@pytest.mark.parametrize("cls",[SteeringCalibration,FeedbackCalibration])
def test_balancer(cls):
    positive,negative = cls(),cls()
    for _ in range(100):
        v = positive.step(6,1,0)
        assert v==-negative.step(1,6,0)
    assert abs(v)<.001
    assert positive.step(0,0,0)==0
    assert positive.step(6,1,3)==1
    assert cls().step(2,2,3)==0
    for bad in (-1,np.nan,np.inf):
        with pytest.raises(ValueError):
            positive.step(1,1,bad)


def test_feedback():
    compare(calibrate.audit(),"20-summary")
    for number,frames in [(22,fresh.audit()),(24,feedback.audit()),(25,validation.validate())]:
        for suffix,d in zip(["initial","summary","windows"][-len(frames):],frames):
            compare(d,f"{number}-{suffix}")


@pytest.mark.parametrize("number,module",[(21,physical),(23,trim),(26,final_body)])
def test_physics(number,module):
    with np.load(f"docs/phase2-a{number}.npz") as f:
        frames = module.audit(f)
    if number==21:
        frames = [frames]
    for suffix,d in zip(["summary","sensory"],frames):
        compare(d,f"{number}-{suffix}")


def test_sensory_and_forward():
    import forward_trace
    compare(forward_trace.modulation(),"27-summary")
    compare(forward_trace.forward(),"28-summary")


def test_excitation_and_restart():
    import restore
    import closed_pair
    for suffix,d in zip(["rank","summary"],restore.audit()):
        compare(d,"29-"+suffix)
    for late in [False,True]:
        compare(closed_pair.audit(late),str(30+late)+"-summary")
