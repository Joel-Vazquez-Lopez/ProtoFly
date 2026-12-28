"""49zzbw. Fresh paired policies with two matched taste classes."""
from importlib import import_module
from pathlib import Path
import sys

import numpy as np
import pandas as pd

paired = import_module("49zzap_live")
PATH = Path("docs/49zzbw-schedule.csv")


def load(freeze=False,tag="49zzbw",base=501000):
    path = Path(f"docs/{tag}-schedule.csv")
    expected = paired.schedule.schedule(base)
    d = expected if freeze else pd.read_csv(path)
    pd.testing.assert_frame_equal(d,expected)
    assert len(d)==d.seed.nunique()==84
    for p in Path("docs").glob("49*-*.csv"):
        if not p.name.startswith(tag+"-") and "seed" in pd.read_csv(p,nrows=0).columns:
            assert not d.seed.isin(pd.read_csv(p,usecols=["seed"]).seed).any(),p
    if freeze:
        d.to_csv(path,index=False,mode="x")
    return d


def audit_contacts(frame):
    assert len(frame)==232
    expected = np.where(frame.contact<0,-1,np.where(frame.episode==5,0,
                        np.where(frame.contact==frame.sugar,1,2)))
    np.testing.assert_array_equal(frame.stimulus,expected)
    assert (frame.loc[frame.stimulus<=0,"drive"]==0).all()
    assert (frame.loc[frame.stimulus>0,"drive"]==1200).all()
    assert (frame.off_drive==0).all()


if __name__=="__main__":
    if sys.argv[1:]==["--freeze"]:
        print(load(True).groupby("history").head(1))
    else:
        paired.report("49zzbw",load,audit_contacts)
