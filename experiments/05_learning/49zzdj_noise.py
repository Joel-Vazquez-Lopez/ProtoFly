"""Reseed only at contact to compare panel effects with input noise."""
from importlib import import_module
from pathlib import Path
import sys
import numpy as np
import pandas as pd

di = import_module("49zzdi_onset")
dh = di.dh
PATH = Path("docs/49zzdj-schedule.csv")


def schedule(freeze=False):
    d = pd.DataFrame([[tag,h,508101+100*i+h] for i,tag in enumerate(dh.TAGS) for h in range(8)],
                     columns=["tag","history","seed"])
    assert d.seed.nunique()==16
    if freeze:
        for path in Path("docs").glob("49*-*.csv"):
            if "seed" in pd.read_csv(path,nrows=0).columns:
                assert not d.seed.isin(pd.read_csv(path,usecols=["seed"]).seed).any(),path
        d.to_csv(PATH,index=False,mode="x")
    else:
        pd.testing.assert_frame_equal(d,pd.read_csv(PATH))
    return d


if __name__=="__main__" and sys.argv[1:]==["--freeze"]:
    print(schedule(True))
