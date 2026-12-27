"""49zzaa. Attribute late decision errors against a paired opposite assignment."""
import numpy as np
import pandas as pd


def late(df, contrib):
    sub = df[df.offset>=2].copy()
    assert len(sub) == 32
    other = sub.set_index(["history","offset","sugar"]).row
    opposite = [other.loc[(r.history,r.offset,1-r.sugar)] for r in sub.itertuples()]
    sub["other_row"] = opposite
    for key in ["seed","first","layout"]:
        np.testing.assert_array_equal(sub[key],df.loc[opposite,key])
    # Each row's margin is aligned to its OWN intended odour.
    # Adding opposite-oriented margins gives the same-odour paired difference.
    sub["shift"] = sub.reader.to_numpy()+df.loc[opposite,"reader"].to_numpy()
    shift = contrib[sub.index]+contrib[opposite]
    np.testing.assert_allclose(shift.sum(axis=1),sub["shift"],rtol=0,atol=1e-7)
    return sub,shift


def main():
    df = pd.read_csv("docs/49zzx-decisions.csv",float_precision="round_trip")
    with np.load("docs/49zzx-attribution.npz") as data:
        sub,shift = late(df,data["contributions"])
        roots = data["roots"]
    sub.to_csv("docs/49zzaa-late.csv",index=False)
    detail = pd.DataFrame(shift,columns=roots.astype(str))
    detail.insert(0,"row",sub.row.to_numpy())
    detail.to_csv("docs/49zzaa-contributions.csv",index=False)
    rows = []
    for name in ["correct","drive","negative_total","bilateral","reader"]:
        win = sub[name] > 0
        counts = win.groupby([sub.sugar,sub.arm]).sum()
        joint = win.groupby([sub.history,sub.offset]).all()
        every = joint.groupby(level=0).sum().min()
        ok = counts.min() >= 6 and counts.groupby(level=0).sum().min() >= 12 and joint.sum()>=12 and every>=1
        rows.append([name,*counts.to_list(),joint.sum(),every,ok])
    summary = pd.DataFrame(rows,columns="score dm1_move dm1_stay dm4_move dm4_stay pairs minimum pass".split())
    print(summary.to_string(index=False))
    summary.to_csv("docs/49zzaa-summary.csv",index=False)
    errors = sub[~sub.correct]
    print(errors["row history arm episode sugar drive reader shift category".split()].round(4).to_string(index=False))
    reader = errors[(errors.category=="reader") & (errors.sugar==0)]
    positive = (reader["shift"]>0).sum()
    print("DM1 reader errors, improved, no improvement",len(reader),positive,len(reader)-positive)
    if len(reader):
        effects = detail[detail.row.isin(reader.row)].drop(columns="row").mean()
        print("largest contributions", effects.reindex(effects.abs().nlargest(5).index).to_dict())


if __name__ == "__main__":
    main()
