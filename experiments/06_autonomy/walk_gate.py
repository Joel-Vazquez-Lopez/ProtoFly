"""Audit the A11 transient intervention against A10's intact conditions."""
import numpy as np
import pandas as pd
from recurrent_report import counts
from matched import groups,SEEDS
import odour


def audit():
    reference = odour.audit()
    rows = []
    for seed in SEEDS:
        g = groups(seed)
        results = []
        for side,sign in [("left",1),("right",-1)]:
            ref = reference[(reference.seed==seed)&(reference["mode"]=="intact")&(reference.high==side)].iloc[0]
            with np.load(f"docs/phase2-a11-{seed}-{side}.npz") as f:
                ge = f["ge"]
                assert set(ge)=={720575940622161366,720575940620541099}
                assert len(f["weights"])==4 and (f["weights"]<0).all()
                assert set(zip(f["pre"],f["post"]))=={(i,j) for i in ge for j in g["DNg100"][0][0]}
                r,t = f["root"],f["t"]
                keep = (t<5000)&~np.isin(r,ge)
                with np.load(f"docs/phase2-a10-{seed}-intact-{side}.npz") as b:
                    for key in ["orns","ot","oi","nl"]:
                        np.testing.assert_array_equal(f[key],b[key])
                    for k in ["root","t"]:
                        np.testing.assert_array_equal(f[k][keep],b[k][b["t"]<5000])
                l,right = counts(r,t,g["DNa02"][0])[:,10:]
                forward = counts(r,t,g["DNg100"][0]).sum(0)[10:]
                target = np.clip(.4*(l-right),-1,1).sum()
                ready = (forward>=4).sum()
                ok = ready>=5 and forward.sum()>ref.forward and sign*target>0 and sign*(l-right).sum()>0
                results.append([seed,side,np.isin(r[t>=5000],ge).sum(),ref.forward,forward.sum(),
                                ready,l.sum(),right.sum(),target,ok])
        contrast = results[0][-2]-results[1][-2]
        rows.extend([row+[contrast,ref.contrast,bool(row[-1] and contrast>=max(4,.5*ref.contrast))]
                     for row in results])
    return pd.DataFrame(rows,columns=("seed high ge baseline_forward forward ready_bins left right target "
                                      "walk_and_sign contrast baseline_contrast passed").split())


if __name__=="__main__":
    d = audit()
    print(d.to_string(index=False))
    d.to_csv("docs/phase2-a11-summary.csv",index=False)
