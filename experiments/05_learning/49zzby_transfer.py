"""49zzby. Unrefitted score ablation across recorded policies."""
import numpy as np
import pandas as pd


def evaluate(tag):
    df = pd.read_csv(f"docs/49zz{tag}-results.csv",float_precision="round_trip")
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0)
    with np.load(f"docs/49zz{tag}-replay.npz") as a:
        if "policy" in df:
            df = df[df.policy==1].copy()
            x = a["diag"][df.index,:,1:]
        else:
            x = a["mbon"]
    assert len(df)==116
    scores = x@beta.to_numpy()
    np.testing.assert_allclose(scores,df[["first_score","second_score"]],atol=1e-7,rtol=0)
    original = scores.argmax(axis=1)^df["first"]
    np.testing.assert_array_equal(original,df.chosen)
    np.testing.assert_array_equal(original==df.sugar,df.correct)
    altered = x@beta.where(model.cell_type!="MBON09",0).to_numpy()
    df["without"] = (altered.argmax(axis=1)^df["first"])==df.sugar
    df["cohort"] = tag
    result = []
    for key in ["correct","without"]:
        early = df[df.episode.between(2,6)].groupby("sugar")[key].sum()
        ret = df[df.episode==6].groupby("initial")[key].sum()
        late = df[df.offset>=2].groupby(["initial","history","offset"])[key].all()
        pair = late.groupby(level=0).sum()
        minimum = late.groupby(level=1).sum().min()
        counts = np.r_[early,ret,pair]
        if key=="correct":
            prior = counts
        qualifies = (np.all(counts>=[17,17,3,3,6,6]) and minimum>=1 and
                     np.all(counts>=prior) and counts.sum()>prior.sum())
        result.append([tag,key,*counts,minimum,((~df.correct)&df[key]).sum(),
                       (df.correct&~df[key]).sum(),qualifies])
    return df[["cohort","history","arm","episode","offset","initial","sugar","target_side",
               "target_order","correct","without"]],result


def main():
    parts,rows = [],[]
    for tag in ["bw","w","am","ap"]:
        d,r = evaluate(tag)
        parts.append(d)
        rows.extend(r)
    out = pd.DataFrame(rows,columns="cohort model early0 early1 return0 return1 late0 late1 minimum gain loss passes".split())
    print(out.to_string(index=False))
    data = pd.concat(parts,ignore_index=True)
    print(data[data.correct!=data.without].groupby(["sugar","target_side","without"]).size())
    data.to_csv("docs/49zzby-decisions.csv",index=False)
    out.to_csv("docs/49zzby-summary.csv",index=False)


if __name__=="__main__":
    main()
