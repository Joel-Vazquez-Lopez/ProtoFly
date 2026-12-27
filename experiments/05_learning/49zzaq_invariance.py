"""49zzaq. Remove one historical position direction in standardized count space."""
import sys
import numpy as np
import pandas as pd

LOCK = "docs/49zzaq-model.csv"


def project(x,b,right):
    d = (x[:,:,0]-x[:,:,1]).mean(axis=(0,1,2))
    s = np.maximum(1.,x.reshape(-1,len(b)).std(0))
    u = right*d/s**2
    assert u@d>0
    candidate = b-(b@d)*u/(u@d)
    np.testing.assert_allclose(candidate@d,0.,atol=1e-10)
    np.testing.assert_array_equal(candidate[~right],0.)
    return candidate,d,s


def historical(scores):
    delta = scores[:,:,0]-scores[:,:,1]
    margins = scores[:,:,:,0]-scores[:,:,::-1,1]
    return np.sqrt(np.mean(delta**2)),(margins[0]>0).sum(),(margins[1]<0).sum()


def fit():
    cells = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    right = (cells.side=="right").to_numpy()
    b = cells.beta.to_numpy()*right
    with np.load("docs/49zzy-training.npz") as a:
        ids = np.searchsorted(a["roots"],cells.root)
        np.testing.assert_array_equal(a["roots"][ids],cells.root)
        x = a["counts"][...,ids].astype(float)
    assert x.shape==(2,26,2,2,30)
    bank = np.repeat([0,1,2],[6,10,10])
    held = np.empty(x.shape[:-1])
    raw = x@b
    metrics,details = [],[]
    for k,name in enumerate(["49za","49zl_far","49zq_far"]):
        test = bank==k
        beta,_,_ = project(x[:,~test],b,right)
        held[:,test] = x[:,test]@beta
        metrics.append([name,*historical(raw[:,test]),*historical(held[:,test])])
        for o in [0,1]:
            changes = (x[:,test,0,o]-x[:,test,1,o]).mean((0,1))*b
            for j in np.flatnonzero(right & cells.cell_type.eq("MBON09").to_numpy()):
                details.append([name,o,cells.root.iloc[j],changes[j],changes.sum()])
    metrics.append(["pooled",*historical(raw),*historical(held)])
    table = pd.DataFrame(metrics,columns="bank rms dm1 dm4 revised_rms revised_dm1 revised_dm4".split())
    details = pd.DataFrame(details,columns="bank odor root contribution total".split())
    beta,d,s = project(x,b,right)
    lock = cells[["root","cell_type","side"]].assign(original=b,projected=beta,delta=d,sd=s)
    r = table.iloc[-1]
    ok = (r.revised_rms<=.9*r.rms and (table.revised_rms<=1.1*table.rms).all() and
          r.revised_dm1>=r.dm1 and r.revised_dm4>=r.dm4)
    return lock,table,details,ok


if __name__=="__main__" and sys.argv[1:]==["--fit"]:
    lock,table,details,ok = fit()
    print(table.to_string(index=False),ok)
    print(details.to_string(index=False))
    lock.to_csv(LOCK,index=False)
    table.to_csv("docs/49zzaq-history.csv",index=False)
    details.to_csv("docs/49zzaq-cells.csv",index=False)
