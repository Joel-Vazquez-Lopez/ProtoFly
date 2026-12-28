"""49zzca. Independent KC odour contrast and first-to-second score changes."""
import numpy as np
import pandas as pd


def contrast():
    d = pd.read_csv("docs/49zzw-results.csv")
    d = d[d.episode.between(2,6)]
    assert len(d)==40
    with np.load("docs/49zzw-replay.npz") as r:
        x = r["counts"][d.index].astype(float)
    return ((x[:,0]-x[:,1])*(1-2*d["first"].to_numpy())[:,None]).mean(0)


def main():
    vector = contrast()
    d = pd.read_csv("docs/49zzbz-results.csv",float_precision="round_trip")
    with np.load("docs/49zzbw-replay.npz") as r:
        base = r["obs"][d.trial]
        orig = r["diag"][d.trial,:,1:].astype(float)
    with np.load("docs/49zzbz-replay.npz") as r:
        test = r["obs"]
        probe = r["diag"][:,:,1:].astype(float)
    for name,x in [("prior",base),("symmetric",test)]:
        d[name] = ((x[:,0]-x[:,1])@vector)*(1-2*d["first"].to_numpy())
        print(name,(d[name]>0).sum(),d[name].median(),(d[name]>0).groupby(d["first"]).sum())
    d["new_error"] = d.correct&~d.probe
    print("new errors",d.groupby(["target_order","first"]).new_error.sum())
    print(d.groupby(["sugar","target_order"])[["margin","probe_margin"]].mean())
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    rows = []
    terms = {}
    for typ,group in model[model.side=="right"].groupby("cell_type"):
        beta = model.beta.where(model.index.isin(group.index),0).to_numpy()
        shifts = (probe-orig)@beta
        delta = (shifts[:,0]-shifts[:,1])*(1-2*d.target_order)
        terms[typ] = delta
        win = (d.probe_margin-delta)>1e-10
        rows.append([typ,delta[d.new_error].mean(),(win&d.new_error).sum(),(~win&d.probe).sum()])
    out = pd.DataFrame(terms)
    np.testing.assert_allclose(out.sum(axis=1),d.probe_margin-d.margin,rtol=0,atol=1e-7)
    out.insert(0,"trial",d.trial)
    rank = pd.DataFrame(rows,columns="cell mean_change gain loss".split())
    print(rank.to_string(index=False))
    rank.to_csv("docs/49zzca-summary.csv",index=False)
    out.to_csv("docs/49zzca-terms.csv",index=False)
    d[["trial","first","target_order","sugar","prior","symmetric","new_error"]].to_csv("docs/49zzca-identity.csv",index=False)


if __name__=="__main__":
    main()
