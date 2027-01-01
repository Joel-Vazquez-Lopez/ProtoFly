"""Reproduce the A103–104 tables from the committed recordings."""
import numpy as np
import pandas as pd
import steering_delivery as delivery
import steering_removal_report as removal
from transfer_checks import tables


def test_delivery():
    frames = delivery.analyze()
    tables(103,frames)
    t = frames["turns"].set_index(["seed","epoch"])
    w = frames["windows"]
    assert not w.loc[w.state=="stop","sent"].any()
    assert set(w.ramp_ms)=={0,10,50}
    for metric in ("yaw","filtered","sent"):
        np.testing.assert_allclose(w.groupby(["seed","epoch"])[metric].sum(),t[metric],atol=1e-10)
    assert t.walking_ms.eq(0).sum()==2


def test_removal():
    with np.load(removal.BASE+"body.npz") as f:
        data = {s:{k.split("_",1)[1]:f[k] for k in f.files if k.startswith(f"{s}_")} for s in removal.SEEDS}
    frames = removal.analyze(data)
    tables(104,frames)
    t = frames["turns"]
    assert t.seed.nunique()==16 and len(t)==135
    assert (t.loc[t.walking_ms==0,"effect"].abs()<1e-7).all()
    np.testing.assert_allclose(t.rightward,-t.side*t.zero)
    np.testing.assert_allclose(t.effect,t.original-t.zero)


def test_fade():
    import steering_fade_report as fade
    with np.load(fade.BASE+"body.npz") as f:
        data = {s:{k.split("_",1)[1]:f[k] for k in f.files if k.startswith(f"{s}_")} for s in removal.SEEDS}
    frames = fade.analyze(data)
    tables(105,frames)
    t = frames["turns"]
    assert t.post_right.notna().equals(t.walking_ms>=100)
    for record in data.values():
        for key,x in record.items():
            if key.endswith("_zero_sent"):
                assert not x[500:].any()
