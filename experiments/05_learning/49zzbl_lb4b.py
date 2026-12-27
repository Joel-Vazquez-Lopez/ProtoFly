"""49zzbl. Sensory identity and two-edge reach for LB4b."""
import ast
from pathlib import Path
import numpy as np
import pandas as pd

FOCAL = 720575940624963786
CB = 720575940613361010


def graph():
    with np.load("results/exp49j.npz") as g:
        roots,u,v,w = (g[k] for k in ["roots","pre","post","signed"])
        cut = np.isin(roots[u],[720575940622161366,720575940620541099]) & np.isin(v,g["walking"])
        assert cut.sum()==4
        w[cut]=0
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t",usecols=["root_id","cell_class","cell_type","cell_sub_class","side","top_nt"]
                      ).set_index("root_id").reindex(roots)
    source = Path("experiments/00_connectome_validation/32_unlabelled_nt_diagnostic.py").read_text()
    sugar = ast.literal_eval(next(node.value for node in ast.parse(source).body
                                  if isinstance(node,ast.Assign) and getattr(node.targets[0],"id",None)=="SUGAR_REFERENCE"))
    stim = np.isin(roots,sugar)
    assert stim.sum()==20
    return roots,u,v,w,ann,stim


def main():
    roots,u,v,w,ann,stim = graph()
    pam = ann.cell_type.fillna("").str.startswith("PAM").to_numpy(dtype=bool)
    ids = np.flatnonzero(ann.cell_type.eq("LB4b").fillna(False))
    trials = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    j = np.searchsorted(roots,CB)
    targets = v[(u==j)&pam[v]&(w>0)]
    samples,events = [],[]
    for row in trials.itertuples():
        h,s = row.history,int(row.delivered)
        assert row.initial==h%2
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            arm = int(row.arm=="stay")
            early,late = r["early"][arm],r["whole"][arm]
        samples.append(late.astype(int))
        with np.load(f"results/exp49zzbh_{h}_{row.arm}.npz") as r:
            a = r["arrivals"][r["spikes"]==FOCAL]
            weight, = r["w"][(r["target"]==CB)&(r["source"]==FOCAL)]
            np.testing.assert_allclose(weight,w[(roots[u]==FOCAL)&(v==j)]*.275)
        # Arrival index zero is the update at 99.9 ms, from a spike at 98.1 ms.
        for k in ids:
            before,inside,tail = -1,-1,-1
            if roots[k]==FOCAL:
                before,inside = (a<19).sum(),(a>=19).sum()
                tail = int(late[k])-inside
                assert 0<=before<=min(19,early[k]) and 0<=tail<=19
            events.append([roots[k],h,s,early[k],late[k],before,inside,tail])
    obs = pd.DataFrame(events,columns="root history sugar early late before inside inferred_tail".split())
    x = np.stack(samples)
    e,s = (x[trials.delivered.to_numpy()==flag] for flag in [False,True])
    for flag in [False,True]:
        assert trials.loc[trials.delivered==flag,"history"].tolist()==list(range(8))
    delta = s-e
    reliable = ((delta>0).sum(0)>=7)&(delta.mean(0)>=1)&((delta[::2]>0).sum(0)>=3)&((delta[1::2]>0).sum(0)>=3)
    rows = []
    for k in ids:
        incoming = w[v==k]
        outgoing = u==k
        cb = w[outgoing&(v==j)].sum()
        a = ann.iloc[k]
        pred = u[(v==k)&(w>0)]
        upstream = (stim[pred]&reliable[pred]).sum()
        rows.append([roots[k],a.side,a.cell_class,a.cell_sub_class,a.top_nt,stim[k],
            (incoming>0).sum(),(incoming<0).sum(),(incoming==0).sum(),
            (w[outgoing]>0).sum(),(w[outgoing]<0).sum(),(w[outgoing]==0).sum(),
            (outgoing&pam[v]).sum(),cb,len(targets) if cb>0 else 0,
            e[:,k].mean(),s[:,k].mean(),(delta[:,k]>0).sum(),reliable[k],upstream,
            not stim[k] and reliable[k] and upstream>0])
    out = pd.DataFrame(rows,columns=("root side category subtype top_nt stimulated pos_in neg_in zero_in "
        "pos_out neg_out zero_out direct_pam cb_weight via_cb empty sugar wins reliable responsive_inputs endogenous").split())
    print(out.to_string(index=False))
    print(obs.merge(out[["root","side"]]).groupby(["side","sugar"])[["early","late"]].mean())
    print(obs[obs.root==FOCAL].sum(numeric_only=True).iloc[3:])
    reach = pd.DataFrame(dict(root=roots[targets],cell=ann.cell_type.iloc[targets].to_numpy(),
        side=ann.side.iloc[targets].to_numpy(),weight=w[(u==j)&pam[v]&(w>0)]))
    print(reach)
    reach.to_csv("docs/49zzbl-targets.csv",index=False)
    obs.to_csv("docs/49zzbl-windows.csv",index=False)
    out.to_csv("docs/49zzbl-summary.csv",index=False)


if __name__=="__main__":
    main()
