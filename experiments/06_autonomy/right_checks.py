"""Recount A53 rotations and integrate the low-pass recurrence step by step."""
import numpy as np
import pandas as pd
from right_report import BASE,audit
from right_replay import MISSES
from gait_replay import commands


def test_right_turns():
    with np.load(BASE+"body.npz") as f:
        assert len(f.files)==40
        data = dict(f)
    stages,rows,gates = audit(data)
    for name,d in zip(["stages","turns","counts"],[stages,rows,gates]):
        pd.testing.assert_frame_equal(d,pd.read_csv(BASE+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-10,rtol=1e-10)
    assert len(stages)==32 and len(rows)==16
    assert set(zip(rows[rows.miss].sequence,rows[rows.miss].seed))==MISSES
    for name,b in data.items():
        tag,seed,mode = name.split("_")
        row = rows[(rows.sequence==tag)&(rows.seed==int(seed))].iloc[0]
        angle = np.angle(np.exp(1j*np.diff(b[-11:,5]))).sum()
        np.testing.assert_allclose(angle,row[mode],atol=1e-10)
    for row in stages.itertuples():
        d = commands(row.sequence,row.seed,"original_gate")
        y = row.initial
        values = []
        walking = []
        for r in d.iloc[row.onset+1:row.onset+11].itertuples():
            for _ in range(500):
                y += .001*(r.target-y)
                values.append(y)
                if r.walking:
                    walking.append(y)
        np.testing.assert_allclose(np.mean(values),row.filtered,atol=1e-10)
        if walking:
            np.testing.assert_allclose(np.mean(walking),row.walking_filtered,atol=1e-10)
        else:
            assert np.isnan(row.walking_filtered)
