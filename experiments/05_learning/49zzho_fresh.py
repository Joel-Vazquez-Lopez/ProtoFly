"""Fresh matched taste seeds for the frozen weighted-count detector."""
from importlib import import_module
from pathlib import Path

import numpy as np
import pandas as pd

ff = import_module("49zzff_dose")


def seeds():
    d = ff.seeds()
    d["seed"] += 10000
    return d


def freeze():
    d = seeds()
    for path in Path("docs").glob("49*-*.csv"):
        if path.name=="49zzho-seeds.csv":
            continue
        fields = [k for k in pd.read_csv(path,nrows=0).columns if "seed" in k.lower()]
        if fields:
            old = pd.read_csv(path,usecols=fields)
            for k in fields:
                assert not pd.to_numeric(old[k],errors="coerce").isin(d.seed).any(),(path,k)
    d.to_csv("docs/49zzho-seeds.csv",index=False)


def sources():
    e = pd.read_csv("docs/49zzhc-sources.csv").query("increase").sort_values("source")
    assert e.weight.tolist()==[5,7,6]
    return e.source.to_numpy()


if __name__=="__main__":
    import sys
    if sys.argv[1]=="freeze":
        freeze()
    else:
        tag = sys.argv[1]
        assert tag in ["co","cs"]
        import_module("49zv_taste").main(0,fresh_events=tag=="co",two_spike_events=tag=="cs",
                                         dose_events=True,trio_events=True)
