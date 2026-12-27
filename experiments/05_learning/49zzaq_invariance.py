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


def margins(df,x,model):
    values = x @ model[["original","projected"]].to_numpy()
    np.testing.assert_allclose(values[:,:,0],df[["first_score","second_score"]],atol=1e-7,rtol=0)
    return (values[:,0]-values[:,1])*(1-2*(df["first"] ^ df.sugar).to_numpy())[:,None]


def balanced(tag,model):
    df = pd.read_csv(f"docs/{tag}-results.csv",float_precision="round_trip")
    with np.load(f"docs/{tag}-replay.npz") as a:
        if tag=="49zzap":
            df = df[df.policy==0]
            x = a["diag"][df.index,:,1:]
        else:
            x = a["mbon"]
    assert len(df)==116
    scores = margins(df,x,model)
    core = df.episode.between(2,6)
    late = df.offset>=2
    ret = df.episode==6
    rows = []
    for k,name in enumerate(["original","projected"]):
        win = pd.Series(scores[:,k]>0,index=df.index)
        early = win[core].groupby(df.sugar).sum()
        returned = win[ret].groupby(df.initial).sum()
        pairs = win[late].groupby([df.initial,df.history,df.offset]).all()
        assert len(pairs)==16
        rows.append([tag,name,*early.tolist(),*returned.tolist(),*pairs.groupby(level=0).sum().tolist(),
                     pairs.groupby(level=1).sum().min()])
    summary = pd.DataFrame(rows,columns="cohort model dm1 dm4 return1 return4 late1 late4 minimum".split())
    a,b = summary.itertuples()
    gain = b.dm1+b.dm4+b.late1+b.late4-a.dm1-a.dm4-a.late1-a.late4
    ok = (b.dm1>=max(17,a.dm1) and b.dm4>=max(17,a.dm4) and min(b.return1,b.return4)>=3 and
          b.return1+b.return4>=a.return1+a.return4 and min(b.late1,b.late4)>=6 and b.minimum>=1 and
          b.late1+b.late4>=a.late1+a.late4 and (tag!="49zzap" or gain>=1))
    out = df[["history","episode","arm","seed","sugar"]].rename(columns={"seed":"source_seed"})
    out[["original","projected"]] = scores
    return summary,out,ok


def swapped(model):
    df = pd.read_csv("docs/49zzam-results.csv",float_precision="round_trip")
    df = df[df.episode.between(2,6)]
    with np.load("docs/49zzam-replay.npz") as a:
        m = margins(df,a["mbon"][df.index],model)
    with np.load("docs/49zzao-counts.npz") as a:
        x = a["diag"][:,:,1:] @ model[["original","projected"]].to_numpy()
    other = (x[:,0]-x[:,1])*(1-2*df.target_order.to_numpy())[:,None]
    left = np.where(df.target_side.to_numpy()[:,None]==0,m,other)
    right = np.where(df.target_side.to_numpy()[:,None]==0,other,m)
    ref = pd.read_csv("docs/49zzao-results.csv")
    np.testing.assert_allclose(np.c_[left[:,0],right[:,0]],ref[["left","right"]],atol=1e-7)
    out = df[["history","seed","sugar"]].rename(columns={"seed":"source_seed"})
    out[["old_left","new_left","old_right","new_right"]] = np.c_[left,right]
    counts = (out.iloc[:,3:]>0).groupby(out.sugar).sum()
    return out,counts,counts.new_left.min()>=19 and counts.new_right[0]>=15 and counts.new_right[1]>=19


if __name__=="__main__" and sys.argv[1:]!=["--fit"]:
    model = pd.read_csv(LOCK,float_precision="round_trip")
    for tag in (["49zzap"] if sys.argv[1:]==["--transfer"] else ["49zzw","49zzam"]):
        summary,out,ok = balanced(tag,model)
        print(summary.to_string(index=False),ok)
        out.to_csv(f"docs/49zzaq-{tag}.csv",index_label="row")
    if tag!="49zzap":
        out,counts,ok = swapped(model)
        print(counts,ok)
        out.to_csv("docs/49zzaq-layout.csv",index_label="row")
