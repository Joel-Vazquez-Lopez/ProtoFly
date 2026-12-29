"""Recompute the public A01–A05 results without simulation dependencies."""
import numpy as np
import pandas as pd
import pytest
import arena_report
import withdrawal_report
import steering
import steering_inputs
import input_balance


def check(d,name):
    pd.testing.assert_frame_equal(d,pd.read_csv(f"docs/phase2-{name}.csv"),
                                  check_dtype=False,check_exact=False,atol=1e-7,rtol=1e-12)


def test_histories():
    rows = []
    for name in steering_inputs.NAMES:
        with np.load(f"docs/phase2-{name}.npz") as f:
            rows.append(arena_report.audit(name,withdrawal_report.read(name),**dict(f)))
    check(pd.concat(rows[:2],ignore_index=True),"a01-summary")
    check(pd.concat(rows[2:],ignore_index=True),"a02-summary")
    d = withdrawal_report.audit()
    check(d,"a02-transition")
    assert rows[0].spikes.sum()==0 and rows[0].walking_s.sum()==0
    assert d.iloc[2:][["persistent","final_walk","bias"]].all().all()


def test_reject_post_drive_pulse():
    d = withdrawal_report.read("withdraw")
    d.loc[101,"pulses"] = 1
    with np.load("docs/phase2-withdraw.npz") as f, pytest.raises(AssertionError):
        arena_report.audit("withdraw",d,**dict(f))


def test_mechanical_controls():
    with np.load("docs/phase2-a03.npz") as f:
        d = steering.audit(f)
    check(d,"a03-summary")
    assert d.passed.all()


def test_steering_inputs():
    e = pd.read_csv("docs/phase2-a04-inputs.csv")
    totals,ranks = steering_inputs.audit(e)
    check(totals,"a04-summary")
    check(ranks,"a04-types")
    assert not ranks.flag.any()
    a,t,hits = input_balance.audit(e)
    check(a,"a05-types")
    check(t,"a05-summary")
    np.testing.assert_array_equal(t.gap,ranks[t.history].sum())
    assert hits==["firing"]
    e.loc[0,"sign"] *= -1
    with pytest.raises(AssertionError):
        steering_inputs.audit(e)
