"""Lateral Orco-like stimulation in A10 with matched random numbers."""
import numpy as np
import pandas as pd
from protofly.connectome.known_neurons import antennal_orco_root_ids


def population(roots):
    a = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                    sep="\t",low_memory=False)
    m = antennal_orco_root_ids(a,roots)
    return np.array(m["left"]+m["right"]),len(m["left"])


def train(seed,n,nl,side):
    rng = np.random.default_rng(seed+10000)
    high = (np.arange(n)<nl)==(side=="left")
    t,i = np.where(rng.random((5000,n))<np.where(high,.01,.002))
    assert np.mean(high[i])>np.mean(high)
    return t+5000,i


def audit():
    from recurrent_report import counts
    from matched import SEEDS,groups
    rows = []
    for seed in SEEDS:
        g = groups(seed)
        for mode in ["intact","six"]:
            results = []
            for side,sign in [("left",1),("right",-1)]:
                with np.load(f"docs/phase2-a10-{seed}-{mode}-{side}.npz") as f:
                    r,t,nl,orns = f["root"],f["t"],int(f["nl"]),f["orns"]
                    ot,oi = train(seed,len(orns),nl,side)
                    np.testing.assert_array_equal(f["ot"],ot)
                    np.testing.assert_array_equal(f["oi"],oi)
                    if mode=="intact" and side=="left":
                        reference = orns,nl
                    np.testing.assert_array_equal(orns,reference[0])
                    assert nl==reference[1]
                    with np.load(f"docs/phase2-a09-{seed}-{mode}.npz") as base:
                        np.testing.assert_array_equal(base["cut"],f["cut"])
                        for key in ["t","root"]:
                            np.testing.assert_array_equal(base[key][base["t"]<5000],f[key][t<5000])
                l,right = counts(r,t,g["DNa02"][0])[:,10:]
                walk = counts(r,t,g["DNg100"][0]).sum(0)[10:]
                target = np.clip(.4*(l-right),-1,1).sum()
                ok = sign*(l-right).sum()>0 and sign*target>0
                results.append([seed,mode,side,nl,len(orns)-nl,(oi<nl).sum(),(oi>=nl).sum(),
                                l.sum(),right.sum(),walk.sum(),(walk>=4).sum(),target,bool(ok)])
            contrast = results[0][-2]-results[1][-2]
            if mode=="intact":
                ref = contrast
            passed = all(row[-1] for row in results) and contrast>=4 and contrast>=.5*max(ref,0)
            rows.extend([row+[contrast,passed,row[10]>=5] for row in results])
    return pd.DataFrame(rows,columns=("seed mode high n_l n_r pulses_l pulses_r left right forward ready_bins "
                                      "target correct contrast directional ready").split())


if __name__=="__main__":
    d = audit()
    print(d.to_string(index=False))
    d.to_csv("docs/phase2-a10-summary.csv",index=False)
