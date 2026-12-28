"""49zzbn. Contact-only sensory control with fixed Poisson stream indices."""
import numpy as np
import pandas as pd


def panel():
    d = pd.read_csv("docs/49zzbm-coverage.csv").sort_values("root_id")
    swaps = {}
    for typ,n in zip(["LB3b","LB3c","LB3d","LB4b"],[1,4,3,2]):
        g = d[d.cell_type==typ]
        for row in g[g.selected].head(n).itertuples():
            pool = g[(g.side=="right")&~g.root_id.isin(swaps.values())&
                     ((g.signed_outputs>0)==(row.signed_outputs>0))]
            swaps[row.root_id] = int(pool.root_id.iloc[0])
    assert len(swaps)==10
    return swaps


def subtype_roots(typ):
    d = pd.read_csv("docs/49zzbm-coverage.csv").sort_values("root_id")
    pool = d[(d.cell_type==typ)&(d.signed_outputs>0)]
    selected = [k for side in ["left","right"] for k in pool[pool.side==side].root_id.head(6)]
    assert len(set(selected))==12
    return selected


def connect(brain,roots,taste,links,targets,subtype=None,part=None):
    from brian2 import Synapses
    swaps = panel()
    new = [brain.index[swaps.get(roots[k],roots[k])] for k in targets]
    if subtype:
        new = [brain.index[k] for k in subtype_roots(subtype)]
    if part is not None:
        new = new[part::2]
        assert len(new)==6
    old = brain.neurons.rfc[targets].copy()
    new_links = Synapses(taste,brain.neurons,model="w : volt",on_pre="v_post += w")
    new_links.connect(i=np.arange(len(new)),j=new)
    brain.net.add(new_links)

    def switch():
        links.w = 0*brain.DEFAULT_PARAMS["w_syn"]
        new_links.w = brain.DEFAULT_PARAMS["w_syn"]*250
        brain.neurons.rfc[targets] = old
        brain.neurons.rfc[new] = 0*old[:len(new)]
    switch.links = new_links
    switch.targets = np.asarray(new)
    return switch


def responders(d):
    x = d.pivot(index="root",columns=["sugar","history"],values="spikes")
    delta = x[1].sort_index(axis=1)-x[0].sort_index(axis=1)
    return delta[(delta.mean(axis=1)>=1)&((delta>0).sum(axis=1)>=7)]


def report():
    from importlib import import_module
    cb = import_module("49zzaj_taste_check").ROOTS
    focal = import_module("49zzbl_lb4b").CB
    targets = pd.read_csv("docs/49zzbl-targets.csv").root.tolist()
    coverage = pd.read_csv("docs/49zzbm-coverage.csv").set_index("root_id")
    swaps = panel()
    old = coverage.index[coverage.selected].to_numpy()
    new = np.array([swaps.get(r,r) for r in old])
    mapping = pd.DataFrame(dict(reference=old,balanced=new,cell=coverage.loc[new].cell_type.to_numpy(),
                                side=coverage.loc[new].side.to_numpy(),signed=coverage.loc[new].signed_outputs.to_numpy()>0))
    assert mapping.balanced.nunique()==20 and mapping.signed.sum()==18
    assert mapping.side.value_counts().to_dict()=={"left":10,"right":10}
    trials = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    cells,checks = [],[]
    with np.load("results/exp49j.npz") as g:
        roots = g["roots"]
    for h in range(8):
        rows = trials[trials.history==h]
        assert rows.arm.tolist()==["move","stay"] and rows.delivered.sum()==1
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            ref = dict(r)
        with np.load(f"results/exp49zzbn_{h}.npz") as r:
            test = dict(r)
        for key in ["roots","indices","side","types"]:
            np.testing.assert_array_equal(test[key],ref[key])
        np.testing.assert_array_equal(roots[test["indices"]],test["roots"])
        for i,row in enumerate(rows.itertuples()):
            for name,d,panel_ids,mn9 in [("reference",ref,old,row.mn9),("balanced",test,new,test["mn9"][i])]:
                counts = d["whole"][i]
                ids = np.searchsorted(roots,panel_ids)
                read = np.searchsorted(roots,cb+[focal]+targets)
                checks.append([name,h,int(row.delivered),mn9,*counts[read],counts[ids].sum(),
                    counts[ids[coverage.loc[panel_ids].side.to_numpy()=="right"]].sum(),
                    np.count_nonzero(d["early"][i]!=ref["early"][i]),np.count_nonzero(counts!=ref["whole"][i])])
            ids = test["indices"]
            spikes = test["whole"][i,ids]
            v = test["v"][i]
            cells.append(pd.DataFrame(dict(history=h,initial=row.initial,arm=row.arm,sugar=int(row.delivered),
                mn9=test["mn9"][i],root=test["roots"],side=test["side"],cell=test["types"],
                early=test["early"][i,ids],spikes=spikes,active=spikes>0,mean_mv=v.mean(1),
                gap_mv=float(test["threshold"])-v.max(1))))
    check = pd.DataFrame(checks,columns=("panel history sugar mn9 cb_left cb_right cb0643 pam10a pam10b "
                                         "inputs right_inputs changed_early changed_late").split())
    check["cb_ok"] = ((check.cb_left>0)&(check.cb_right>0))==check.sugar
    check["mn9_ok"] = (check.mn9>=30)==check.sugar
    print(check.groupby(["panel","sugar"]).mean().to_string())
    data = pd.concat(cells,ignore_index=True)
    summary = import_module("49zzah_reward").summarize(data)
    print(summary.to_string(index=False))
    print("individual",responders(data))
    mapping.to_csv("docs/49zzbn-panel.csv",index=False)
    check.to_csv("docs/49zzbn-contacts.csv",index=False)
    data.to_csv("docs/49zzbn-cells.csv",index=False)
    summary.to_csv("docs/49zzbn-summary.csv",index=False)


if __name__=="__main__":
    report()
