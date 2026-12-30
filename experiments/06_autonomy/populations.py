"""A46. Direct comparison of central olfactory populations."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from recovery import simulate,groups,SEEDS as ORDERS,walk
from recovery_report import bins
from replication import SEEDS
from local_report import audit as evaluate

SCOPES = ["ALLN","ALPN"]
BASE = "docs/phase2-a46-"


def path(scope,tag,seed):
    if scope=="mixed":
        return Path(f"docs/phase2-a47-{tag}-{seed}-0.25.npz")
    return Path(f"{BASE}{scope}-{tag}-{seed}-0.25.npz")


def run(seed,scopes=SCOPES):
    assert seed in SEEDS
    for scope in scopes:
        for tag in ["a39","a42"]:
            if not path(scope,tag,seed).exists():
                simulate(seed,[.25],tag,central_class=scope)


def audit(scopes=SCOPES):
    full,gates,selected = [],[],{}
    for scope in scopes:
        d,m = evaluate(scope)
        for i,row in d.iterrows():
            seed = row.seed
            g = groups(ORDERS[(seed-1)%2])
            with np.load(path(scope,row.sequence,seed)) as f:
                ids = f["selected"]
                np.testing.assert_array_equal(selected.setdefault(scope,ids),ids)
                count = bins(f["t"],f["root"],g["DNg100"][0][0])
                d.loc[i,"forward"] = count[120:].sum()
                d.loc[i,"cue_walking"] = walk(count)[30:50].sum()
        full.append(d.assign(population=scope))
        gates.append(m.assign(population=scope))
    if len(scopes)==2:
        assert not set(selected["ALLN"]).intersection(selected["ALPN"])
    return pd.concat(full,ignore_index=True),pd.concat(gates,ignore_index=True)


if __name__=="__main__":
    if sys.argv[1]=="score":
        for label,d in zip(["summary","gates"],audit()):
            print(d.round(3).to_string(index=False))
            d.to_csv(BASE+label+".csv",index=False)
    else:
        run(int(sys.argv[1]))
