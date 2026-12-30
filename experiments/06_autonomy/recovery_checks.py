"""Reproduce the measured post-odour histories from compact public evidence."""
import pandas as pd
import recovery_report
import adapt_screen
import adapt_report
import above


def compare(d,stem):
    pd.testing.assert_frame_equal(d,pd.read_csv(f"docs/phase2-a{stem}.csv"),
                                  check_dtype=False,check_exact=False,atol=1e-8,rtol=1e-10)


def test_withdrawal():
    for k,d in zip(["summary","rank","motor"],recovery_report.audit()):
        compare(d,"32-"+k)


def test_isolated_adaptation():
    for k,d in zip(["direct","screen"],adapt_screen.audit()):
        compare(d,"33-"+k)


def test_recurrent_adaptation():
    compare(adapt_report.score(),"34-summary")


def test_upstream():
    for k,d in zip(["summary","rank","effects"],above.audit()):
        compare(d,"35-"+k)


def test_sensory_adaptation():
    compare(adapt_report.sensory(),"36-summary")


def test_fresh_restart():
    import restart
    import numpy as np
    compare(restart.neural(),"37-summary")
    with np.load("docs/phase2-a38.npz") as f:
        compare(restart.body(f),"38-summary")
