"""49zzbx. Error reach and static MBON contributions."""
import numpy as np
import pandas as pd


def analyze(df,diag,cells):
    d = df[df.policy==1].copy()
    d["affected"] = False
    for err in d[~d.taste_ok].itertuples():
        d.loc[(d.history==err.history)&(d.episode>err.episode)&
              ((d.arm==err.arm)|(err.arm=="prefix")),"affected"] = True
    late = d[d.offset>=2].copy()
    late["bound"] = late.correct|late.affected
    pairs = late.groupby(["initial","history","offset"])[["correct","bound"]].all().reset_index()
    d = d[(d.episode==6)|(d.offset>=2)].copy()
    d["phase"] = np.where(d.episode==6,"return","late")
    counts = diag[d.index,:,1:]
    beta = cells.beta.where(cells.side=="right",0).to_numpy()
    scores = counts@beta
    np.testing.assert_allclose(scores,d[["first_score","second_score"]],atol=1e-7,rtol=0)
    target = d.target_order.to_numpy()
    assert np.array_equal(scores.argmax(axis=1)==target,d.correct)
    sign = (1-2*target)
    d["margin"] = (scores[:,0]-scores[:,1])*sign
    parts,rows = [],[]
    for name in sorted(cells.loc[cells.side=="right","cell_type"].unique()):
        b = beta*(cells.cell_type==name).to_numpy()
        part = (counts[:,0]-counts[:,1])@b*sign
        parts.append(part)
        without = (counts@(beta-b)).argmax(axis=1)==target
        for row,val,win in zip(d.itertuples(),part,without):
            rows.append([row.Index,name,val,win])
    np.testing.assert_allclose(np.sum(parts,axis=0),d.margin,atol=1e-7,rtol=0)
    cols = ["history","initial","episode","arm","offset","phase","sugar","target_side",
            "target_order","correct","affected","margin"]
    detail = pd.DataFrame(rows,columns="trial cell contribution without".split()).join(d[cols],on="trial")
    keep = detail[~detail.affected]
    results = []
    for (phase,name),g in keep.groupby(["phase","cell"]):
        errors = g[~g.correct]
        gain = errors.without.sum()
        cost = (g.correct&~g.without).sum()
        results.append([phase,name,len(errors),(errors.contribution<0).sum(),errors.contribution.mean(),
                        gain,cost,len(errors)>0 and 2*gain>=len(errors) and cost<=1])
    rank = pd.DataFrame(results,columns="phase cell errors opposed mean gain cost priority".split())
    return pairs,d[cols],detail,rank


if __name__=="__main__":
    df = pd.read_csv("docs/49zzbw-results.csv",float_precision="round_trip")
    cells = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    with np.load("docs/49zzbw-replay.npz") as r:
        pairs,d,detail,rank = analyze(df,r["diag"],cells)
    print(pairs.groupby("initial")[["correct","bound"]].sum())
    print(d[~d.correct].to_string())
    print(rank.sort_values(["phase","mean"]).to_string(index=False))
    for label,table in zip(["bound","decisions","contributions","ranking"],[pairs,d,detail,rank]):
        table.to_csv(f"docs/49zzbx-{label}.csv",index=label=="decisions",index_label="trial" if label=="decisions" else None)
