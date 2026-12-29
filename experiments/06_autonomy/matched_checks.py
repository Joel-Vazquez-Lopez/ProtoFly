"""Public checks for the matched-drive series."""
import numpy as np
import pandas as pd
import pytest
import matched
import matched_report


def test_matched_histories():
    a,_,_ = matched_report.audit()
    pd.testing.assert_frame_equal(a,pd.read_csv("docs/phase2-a06-summary.csv"),check_dtype=False)
    assert a.groupby("seed").size().tolist()==[9,9]
    assert not np.array_equal(*[matched.pairs(s)[:,1] for s in matched.SEEDS])


def test_reject_changed_stimulation():
    seed = matched.SEEDS[0]
    with np.load(f"docs/phase2-a06-{seed}.npz") as f:
        d = dict(f)
    d["tick"][-1] = 50000
    with pytest.raises(AssertionError):
        matched_report.score(seed,d)


def compare(d,stem):
    pd.testing.assert_frame_equal(d,pd.read_csv(f"docs/phase2-{stem}.csv"),check_dtype=False,
                                  check_exact=False,atol=1e-8,rtol=1e-10)


def test_arrival_reconstruction():
    import arrival
    edges = pd.read_csv("docs/phase2-a04-inputs.csv")
    targets = matched.groups(matched.SEEDS[0])["DNa02"][0][0]
    for k,d in zip(["summary","details","rank"],arrival.audit("a07",edges,targets)):
        compare(d,"a07-"+k)


def test_sign_change():
    import reversal
    for k,d in zip(["summary","trace","rank"],reversal.audit()):
        compare(d,"a08-"+k)


def test_recurrent_controls():
    import recurrent_report
    d = recurrent_report.audit()
    compare(d,"a09-summary")
    assert set(d.loc[d.passed,"mode"])=={"six"}


def test_odour():
    import odour
    compare(odour.audit(),"a10-summary")


def test_walk_gate():
    import walk_gate
    compare(walk_gate.audit(),"a11-summary")


def test_command_persistence():
    import command_replay
    compare(command_replay.audit(),"a12-summary")
    assert command_replay.replay([3,4,1,2,1,1,3]).tolist()==[False,True,True,True,True,False,False]


def test_upstream_replay():
    import upstream
    for k,d in zip(["summary","details","effects","rank"],upstream.audit()):
        compare(d,"a13-"+k)


def test_paired_projections():
    import projection
    d = projection.audit()
    compare(d,"a14-summary")
    assert len(d)==30 and d.exact.all()
    first = d[d.contributes]
    assert set(first.seed)==set(matched.SEEDS) and (first.w_l!=first.w_r).all()
