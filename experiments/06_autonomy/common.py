"""A19. External PS019 input versus internal inhibition."""
import sys
import pandas as pd
import numpy as np
from late_routes import simulate,audit as branch_audit
from matched import SEEDS

MODES = ["intact","PS019","negative","both"]


def select(mode):
    e = pd.read_csv("docs/phase2-a16-inputs.csv")
    names = pd.read_csv("docs/phase2-a18-names.csv")
    ext = e.pre_root_id.isin(names.loc[names.cell_type=="PS019","root_id"])
    neg = e.pre_root_id.isin(e.post_root_id)&(e.sign<0)
    assert ext.any() and not (ext&neg).any()
    e = e[(ext&(mode in ["PS019","both"]))|(neg&(mode in ["negative","both"]))].copy()
    e["weight_v"] = e.sign*e.syn_count*.000275
    return list(e.itertuples())


def audit():
    a = branch_audit("a19",MODES,select)
    for seed in SEEDS:
        with np.load(f"docs/phase2-a17-{seed}-negative.npz") as x, np.load(f"docs/phase2-a19-{seed}-negative.npz") as y:
            for k in x.files:
                np.testing.assert_array_equal(x[k],y[k])
    return a


if __name__=="__main__":
    if sys.argv[1]=="score":
        a = audit()
        print(a.round(3).to_string(index=False))
        a.to_csv("docs/phase2-a19-summary.csv",index=False)
    else:
        simulate(int(sys.argv[1]),"a19",MODES,select)
