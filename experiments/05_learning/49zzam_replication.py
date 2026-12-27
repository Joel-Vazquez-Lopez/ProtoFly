"""Fresh seeds, unchanged 49zzw code and criteria."""
from importlib import import_module
from pathlib import Path
import sys
import pandas as pd

base = import_module("49zzw_schedule")
PATH = Path("docs/49zzam-schedule.csv")


def load():
    df = pd.read_csv(PATH)
    pd.testing.assert_frame_equal(df,base.schedule(498000))
    assert len(df)==df.seed.nunique()==84
    for p in Path("docs").glob("49*-*.csv"):
        # These two follow-ups deliberately replay the frozen 49zzam seeds.
        if p.name.startswith(("49zzam-", "49zzan-", "49zzao-")):
            continue
        if "seed" in pd.read_csv(p,nrows=0).columns:
            prior = pd.read_csv(p,usecols=["seed"])
            assert not df.seed.isin(prior.seed).any(),p
    return df


if __name__=="__main__":
    if sys.argv[1:]==["--freeze"]:
        base.schedule(498000).to_csv(PATH,index=False,mode="x")
        print(load().groupby("history").head(1))
    else:
        import_module("49zzw_report").main("49zzam",sys.modules[__name__])
