"""49zzag. Calibrate on 49zzp and test on disjoint decision records."""
import sys
import numpy as np
import pandas as pd

LOCK = "docs/49zzag-model.csv"


def load(tag):
    df = pd.read_csv(f"docs/{tag}-results.csv")
    with np.load(f"docs/{tag}-replay.npz") as f:
        x = f["mbon"].astype(float)
    return df,x


def margins(df,x,beta):
    diff = x[:,0].astype(float)-x[:,1]
    return (diff @ beta)*(1-2*(df["first"] ^ df.sugar))


def fit():
    cells = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    df,x = load("49zzp")
    orig = cells.beta.where(cells.side=="right",0).to_numpy()
    np.testing.assert_allclose(x @ orig,df[["first_score","second_score"]],atol=1e-7,rtol=0)
    use = df.episode.between(2,6) | df.offset.isin([2,3])
    assert use.sum()==36
    a = (x[use,0]-x[use,1])[:,cells.side=="right"]
    y = (1-2*(df["first"] ^ df.sugar))[use].to_numpy()
    scale = np.maximum(1,np.sqrt((a*a).mean(0)))
    z = a/scale
    beta = np.linalg.solve(z.T @ z + 10*np.eye(z.shape[1]), z.T @ y)/scale
    model = cells[["root","side"]].copy()
    model["original"] = orig
    model["paired"] = 0.
    model.loc[cells.side=="right","paired"] = beta
    return model


def evaluate(tag,df,x):
    model = pd.read_csv(LOCK,float_precision="round_trip")
    out = df.copy()
    for col in ["original","paired"]:
        out[col] = margins(df,x,model[col].to_numpy())
    np.testing.assert_allclose(out.original,df.margin,rtol=0,atol=1e-7)
    out.to_csv(f"docs/49zzag-{tag}.csv",index=False)
    if tag=="balanced":
        for col in ["original","paired"]:
            good = out[col]>0
            core = good[df.episode.between(2,6)].groupby(df.sugar).sum()
            returns = good[df.episode==6].sum()
            pairs = good[df.offset>=2].groupby([df.history,df.offset]).all()
            minimum = pairs.groupby(level=0).sum().min()
            print(col, core.tolist(),returns,pairs.sum(),minimum)
        return core.min()>=18 and returns>=7 and pairs.sum()>=14 and minimum>=1
    wins = (out[["original","paired"]]>0).groupby([df.context,df.sugar]).sum()
    print(wins)
    diff = wins.paired-wins.original
    return diff.min()>=0 and diff.sum()>=2


if __name__=="__main__":
    if sys.argv[1:]==["--fit"]:
        fit().to_csv(LOCK,index=False)
    else:
        ok = evaluate("balanced",*load("49zzw"))
        print("balanced pass",ok)
        if sys.argv[1:]!=["--balanced"]:
            df = pd.read_csv("docs/49zzaf-results.csv")
            with np.load("docs/49zzaf-counts.npz") as data:
                mbon = data["diag"][:,:,1:]
            ix = df["mode"]=="actual"
            fresh = evaluate("fresh",df[ix],mbon[ix])
            print("fresh pass",fresh,"advance",fresh and ok)
