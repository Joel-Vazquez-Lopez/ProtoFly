"""49zzbm. Paired source subtraction and coverage of the reference stimulus."""
from importlib import import_module
import numpy as np
import pandas as pd

bk = import_module("49zzbk_strength")
bl = import_module("49zzbl_lb4b")


def coverage():
    roots,u,v,w,ann,stim = bl.graph()
    names = ann.cell_type.fillna("unknown")
    sub = ann.loc[names.isin(names[stim])].copy().fillna("unknown")
    sub["selected"] = sub.index.isin(roots[stim])
    sub["signed_outputs"] = np.bincount(u[w!=0],minlength=len(roots))[np.searchsorted(roots,sub.index)]
    sub["unsigned_outputs"] = np.bincount(u[w==0],minlength=len(roots))[np.searchsorted(roots,sub.index)]
    print(sub.groupby(["cell_type","side"]).selected.agg(["sum","size"]))
    sub.to_csv("docs/49zzbm-coverage.csv")


def summarize(data):
    rows = []
    for name,d in data.groupby("mode"):
        e,s = (d[d.sugar==i].sort_values("history").reset_index(drop=True) for i in [0,1])
        assert e.history.tolist()==s.history.tolist()==list(range(8))
        m,p = s.mean_v-e.mean_v,s.peak-e.peak
        signal = (m>0).sum()>=7 and (p>0).sum()>=7 and m.mean()>=.1 and p.mean()>=.25
        hit,other = (g.step4.to_numpy()>=0 for g in [s,e])
        rows.append([name,m.mean(),p.mean(),(m>0).sum(),(p>0).sum(),signal,hit.sum(),other.sum(),bk.passes(hit,other)])
    return pd.DataFrame(rows,columns="mode mean_gain peak_gain mean_wins peak_wins signal sugar4 empty4 pass4".split())


def main():
    coverage()
    rows = []
    for mid,h,s,v,g,trains in bk.records():
        if mid!=bl.CB:
            continue
        lb,other,neg = np.zeros((3,9000))
        for src,kicks in trains.items():
            if src==bl.FOCAL:
                assert kicks.min()>=0
                lb += kicks
            elif kicks.max()>0:
                other += kicks
            else:
                neg += kicks
        traces = {}
        for name,k in [("intact",lb+other),("omit",other),("only",lb),("none",np.zeros_like(lb))]:
            x = bk.integrate(v[0],g[0],neg+k)
            traces[name] = x
            assert bk.first(x)==-1
            rows.append([h,s,name,x.mean(),x.max(),bk.first(bk.integrate(v[0],g[0],neg+4*k))])
        np.testing.assert_allclose(traces["intact"],v[1:],atol=1e-6,rtol=0)
        np.testing.assert_allclose(traces["intact"]+traces["none"],traces["omit"]+traces["only"],atol=1e-6,rtol=0)
    d = pd.DataFrame(rows,columns="history sugar mode mean_v peak step4".split())
    out = summarize(d)
    m = d.pivot(index="history",columns=["mode","sugar"],values="mean_v")
    gain = m["intact"][1]-m["intact"][0]
    print(out.to_string(index=False))
    print("loss",1-(m["omit"][1]-m["omit"][0])/gain,"min gain",gain.min())
    d.to_csv("docs/49zzbm-windows.csv",index=False)
    out.to_csv("docs/49zzbm-summary.csv",index=False)


if __name__=="__main__":
    main()
