"""Score matched native CB0631 and PAM11 voltages in mV."""
import numpy as np
import pandas as pd


def collect():
    records = []
    for cohort in ["bp","bs"]:
        for panel in ["LB3c","LB3d"]:
            for h in range(8):
                tag = f"49zz{cohort}_{panel}_{h}"
                with np.load(f"results/exp49zzcy_{tag}.npz") as r,np.load(f"results/exp{tag}.npz") as orig:
                    np.testing.assert_array_equal(r["roots"],[720575940638663221,720575940616882757])
                    for k in ["early","whole","mn9"]:
                        np.testing.assert_array_equal(r[k],orig[k])
                    records.append((r["v"][0],r["threshold"],r["whole"][0,r["indices"]]))
    return dict(zip(["v","threshold","late"],map(np.stack,zip(*records))))


def audit(a):
    assert a["v"].shape==(32,2,10000) and np.isfinite(a["v"]).all()
    assert not a["late"].any() and np.unique(a["threshold"]).size==1
    threshold = a["threshold"][0]
    rows = []
    for k,cohort in enumerate(["bp","bs"]):
        for j,cell in enumerate(["CB0631","PAM11"]):
            x = a["v"][16*k:16*k+16,j].reshape(2,8,10000)
            for name,v in [("early",x[:,:,:1000]),("late",x[:,:,1000:])]:
                mean,peak = v.mean(2),v.max(2)
                delta = mean[0]-mean[1]
                pos = delta>0
                gap = threshold-peak[0]
                rows.append([cohort,cell,name,threshold,*mean.mean(1),delta.mean(),
                             (peak[0]-peak[1]).mean(),pos.sum(),pos[::2].sum(),pos[1::2].sum(),
                             gap.min(),(gap<=1).sum(),delta.mean()>=.1 and pos.sum()>=7 and
                             min(pos[::2].sum(),pos[1::2].sum())>=3])
    return pd.DataFrame(rows,columns="cohort cell window threshold sugar other gain peak_gain n even odd min_gap near response".split())


if __name__=="__main__":
    a = collect()
    d = audit(a)
    print(d.to_string(index=False))
    d.to_csv("docs/49zzcy-results.csv",index=False)
    np.savez_compressed("docs/49zzcy-replay.npz",**a)
