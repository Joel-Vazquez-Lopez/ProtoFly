"""49zzx. Measure input, spike and native relay responses on matched samples."""
import numpy as np
import pandas as pd


def paired(df, x, odor):
    """x axes: trial, presentation, optional channels. Return rewarded minus unrewarded."""
    keys = ["history","offset"]
    ix = df[df.offset >= 0].pivot(index=keys,columns="arm",values="row").reset_index()
    a, b = [df.loc[ix[k]].reset_index(drop=True) for k in ("move","stay")]
    cols = ["seed","first","layout","episode"]
    np.testing.assert_array_equal(a[cols], b[cols])
    assert (a.sugar != b.sugar).all()
    rewarded = np.where(a.sugar == odor, ix.move, ix.stay)
    other = np.where(a.sugar == odor, ix.stay, ix.move)
    order = a["first"].to_numpy() ^ odor
    delta = x[rewarded,order]-x[other,order]
    np.testing.assert_array_equal(delta[ix.offset == 0], np.zeros_like(delta[ix.offset == 0]))
    ix["side"] = a.layout ^ odor
    return ix, delta


def stats(ix, values):
    late = ix.offset >= 2
    x = values[late]
    left = x[ix.side[late].to_numpy() == 0]
    right = x[ix.side[late].to_numpy() == 1]
    assert len(left) == len(right) == 8
    return dict(mean=x.mean(),positive=(x>0).sum(),unchanged=(x==0).sum(),
                left=left.mean(),right=right.mean(),left_wins=(left>0).sum(),right_wins=(right>0).sum(),
                early=values[ix.offset == 1].mean(), reliable=bool(x.mean() >= 1 and (x>0).sum() >= 12
                and (left>0).sum() >= 5 and (right>0).sum() >= 5))


def native(df, x, roots):
    routes = pd.read_csv("docs/49zzx-routes.csv")
    where = {k:i for i,k in enumerate(roots)}
    stages, records, pairs = [], [], []
    for odor in (0,1):
        ix, delta = paired(df,x.astype(float),odor)
        pairs.append(pd.concat([ix.assign(odor=odor),pd.DataFrame(delta,columns=roots.astype(str))],axis=1))
        for route,g in routes.groupby("route",sort=False):
            first = None
            for r in g.itertuples():
                raw = delta[:,where[r.root]]
                values = stats(ix,raw*r.expected)
                missing = first is None and not values["reliable"]
                if missing:
                    first = r.step
                stages.append(dict(odor=odor,route=route,root=r.root,step=r.step,cell=r.type,
                                   side=r.side,sign=r.expected,first_failure=missing,
                                   raw_mean=raw[ix.offset>=2].mean(),**values))
            records.append(dict(odor=odor,route=route,family=r.family,source=g.type.iloc[0],
                                end=r.type,end_side=r.side,passes=first is None,
                                first_failed_step=first,first_failed_cell=None if first is None else g.type.iloc[first]))
    stages = pd.DataFrame(stages)
    routes = pd.DataFrame(records)
    stages.to_csv("docs/49zzx-stages.csv",index=False)
    routes.to_csv("docs/49zzx-summary.csv",index=False)
    pd.concat(pairs,ignore_index=True).to_csv("docs/49zzx-deltas.csv",index=False)
    print(routes.groupby(["family","odor","first_failed_step"],dropna=False).size())
    print(stages[stages.route.str.startswith("motor")].drop_duplicates(["odor","root"])[
        "odor cell side root sign raw_mean positive unchanged left_wins right_wins reliable".split()].to_string(index=False))


def drive(obs, traces, weights):
    full = obs @ weights
    loss = (obs*np.clip(32*traces[:,None,:],0,.8)) @ weights
    assert (full.sum(2)>0).all()
    cells = np.divide(loss,full,out=np.full_like(loss,np.nan),where=full>0)
    return loss.sum(2)/full.sum(2), cells


def decisions(df, obs, traces, mbon):
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    with np.load("docs/49zzx-weights.npz") as w:
        np.testing.assert_array_equal(w["target_roots"],model.root)
        aggregate, cells = drive(obs,traces,w["weights"])
    ix = np.arange(len(df))
    target = df.target_order.to_numpy()

    def diff(x):
        return x[ix,target]-x[ix,1-target]

    count_diff = diff(mbon.astype(float))
    beta = model.beta.where(model.side == "right",0).to_numpy()
    contributions = count_diff*beta
    scores = df.copy()
    scores["drive"] = diff(aggregate)
    scores["negative_total"] = -count_diff.sum(1)
    scores["bilateral"] = count_diff @ model.beta.to_numpy()
    scores["reader"] = contributions.sum(1)
    np.testing.assert_allclose(scores.reader,df.margin,rtol=0,atol=1e-7)
    scores["category"] = np.select([df.correct,df.chosen != df.contact,scores.drive <= 0],
                                    ["correct","movement","drive"],default="reader")
    scores.to_csv("docs/49zzx-decisions.csv",index=False)
    core = df.episode.between(2,6)
    table, details = [], []
    for odor in (0,1):
        mask = core & (df.sugar == odor)
        errors = mask & ~df.correct
        print("target",odor,"errors",scores.loc[mask,"category"].value_counts().to_dict())
        for col in ["drive","negative_total","bilateral","reader"]:
            x = scores.loc[mask,col]
            wins = (x>0).groupby(df.target_side[mask]).sum()
            table.append([odor,col,(x>0).sum(),*wins.tolist(),x.median(),(x>0).sum()>=17 and wins.min()>=8])
        for j,r in enumerate(model.itertuples()):
            effect = contributions[:,j]
            loss = diff(cells)[:,j]
            details.append([odor,r.root,r.cell_type,r.side,beta[j],np.isfinite(loss[mask]).sum(),
                            pd.Series(loss[mask]).mean(),count_diff[mask,j].mean(),effect[mask].mean(),
                            effect[errors].mean() if errors.any() else np.nan,
                            ((scores.reader[mask]-effect[mask])>0).sum()])
    table = pd.DataFrame(table,columns="odor score wins left right median passed".split())
    print(table.to_string(index=False))
    table.to_csv("docs/49zzx-comparison.csv",index=False)
    details = pd.DataFrame(details,columns="odor root type side beta valid_drive mean_loss count_diff contribution on_errors without".split())
    details.to_csv("docs/49zzx-cells.csv",index=False)
    for odor in (0,1):
        print(details[(details.odor==odor)&(details.beta!=0)].sort_values("on_errors").round(4).to_string(index=False))
    np.savez_compressed("docs/49zzx-attribution.npz",roots=model.root.to_numpy(),loss=cells,
                        contributions=contributions,counts=count_diff)


def main():
    df = pd.read_csv("docs/49zzw-results.csv",float_precision="round_trip")
    df["row"] = df.index
    with np.load("docs/49zzw-replay.npz") as data:
        decisions(df,data["counts"],data["traces"],data["mbon"])
        native(df,data["neurons"],data["roots"])


if __name__ == "__main__":
    main()
