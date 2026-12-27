"""49zzau. Paired approach, onset and sustained taste measurements."""
import numpy as np
import pandas as pd


def summary(df):
    rows = []
    for root,g in df.groupby("root"):
        assert len(g)==8
        below = (g.before<=-54).sum()
        frac = (-45-g.sugar)/(-45-g.before)
        remaining = (frac>=.75).sum()
        rows.append([root,g.cell.iloc[0],g.side.iloc[0],g.before.mean(),below,remaining,frac.mean(),
                     (g.on_sugar-g.on_empty).mean(),(g.sugar-g["empty"]).mean(),
                     (g.sugar-g.before).mean(),(g["empty"]-g.before).mean(),below>=7 and remaining>=7])
    return pd.DataFrame(rows,columns=("root cell side before below remaining fraction early_effect "
                                      "late_effect sugar_shift empty_shift established").split())


def report():
    df = pd.read_csv("docs/49zzw-results.csv")
    samples = []
    for h in range(8):
        g = df[(df.history==h)&(df.offset==0)]
        assert g.arm.tolist()==["move","stay"] and g.delivered.sum()==1
        with np.load(f"results/exp49zzau_{h}.npz") as r:
            empty,sugar = r["v"][np.argsort(g.delivered.to_numpy())]
            np.testing.assert_array_equal(empty[:,:2000],sugar[:,:2000])
            assert sugar.shape==(9,12000)
            samples.append(pd.DataFrame(dict(history=h,root=r["roots"],cell=r["types"],side=r["side"],
                before=empty[:,:2000].mean(1),on_empty=empty[:,2000:3000].mean(1),
                on_sugar=sugar[:,2000:3000].mean(1),empty=empty[:,3000:].mean(1),sugar=sugar[:,3000:].mean(1))))
    data = pd.concat(samples,ignore_index=True)
    stats = summary(data)
    ref = pd.read_csv("docs/49zzas-summary.csv")
    np.testing.assert_array_equal(stats.root,ref.root)
    np.testing.assert_allclose(stats.late_effect,ref.delta,atol=1e-10)
    print(stats.round(4).to_string(index=False))
    print("established",stats.established[ref.signature].sum(),"of",ref.signature.sum())
    data.to_csv("docs/49zzau-pairs.csv",index=False)
    stats.to_csv("docs/49zzau-summary.csv",index=False)


if __name__=="__main__":
    report()
