"""Reconstruct A51 connection strengths from the preceding receptor spike counts."""
import numpy as np
from depression_report import audit as score, GE, F

BASE = "docs/phase2-a51-"


def verify(f,edges,windows=140):
    pairs = list(zip(f["pre"],f["post"]))
    assert len(pairs)==4 and set(pairs)=={(i,j) for i in GE for j in F}
    weights = np.array([edges.loc[pair,"weight_v"] for pair in pairs])
    np.testing.assert_allclose(f["initial"],weights,atol=1e-14,rtol=0)
    left,right = [np.histogram(f[side+"_ticks"],bins=np.arange(windows+1)*500)[0] for side in ["left","right"]]
    np.testing.assert_array_equal(left+right,f["pooled"])
    l,r = left/int(f["nl"]),right/(int(f["n"])-int(f["nl"]))
    contrast = np.divide(abs(l-r),l+r,out=np.zeros(windows),where=(l+r)>=1)
    scale = np.r_[1.,np.clip(1.98-3.92*contrast[:-1],.02,1.)]
    np.testing.assert_allclose(f["weights"],scale[:,None]*weights,rtol=0,atol=1e-14)
    return scale[30:50].mean()


def audit():
    d,gates = score("bilateral",BASE,verify)
    for i,row in d.iterrows():
        with np.load(f"{BASE}{row.sequence}-{row.seed}-0.25.npz") as f:
            scale = f["weights"][:,0]/f["initial"][0]
            d.loc[i,"weak_fraction"] = scale[60:80].mean()
            d.loc[i,"strong_modulated"] = (scale[30:50]<1).sum()
            d.loc[i,"weak_modulated"] = (scale[60:80]<1).sum()
    return d,gates


if __name__=="__main__":
    d,gates = audit()
    for name,frame in [("summary",d),("gates",gates)]:
        frame.to_csv(BASE+name+".csv",index=False)
    print(gates.to_string(index=False))
    print(d[["seed","sequence","air","before","first_bin","post3","cue_walk","joint","fraction","weak_fraction","overshoot"]].round(3).to_string(index=False))
    print(d[["cue_walk","correct","joint","reference_walk","reference_joint","overshoot","strong_modulated","weak_modulated"]].sum())
    print(d[["fraction","weak_fraction"]].mean())
    print("both signs",sum((d.left>0)&(d.right<0)),"sustained",sum(d.post3>=16))
