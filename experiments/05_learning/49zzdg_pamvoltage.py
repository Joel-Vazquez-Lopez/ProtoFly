"""Archived late PAM08 voltage and proximity to threshold."""
import numpy as np
import pandas as pd

PRIMARY = [720575940604479590,720575940619299054,720575940623398524]


def collect():
    ref = pd.read_csv("docs/49zzdf-inputs.csv")
    samples = []
    for tag in ["bp","bs"]:
        pam = pd.read_csv(f"docs/49zz{tag}-pam.csv")
        for panel in ["LB3c","LB3d"]:
            for h in range(8):
                g = ref[(ref.tag==tag)&(ref.panel==panel)&(ref.history==h)].sort_values("root")
                c = pam[(pam.panel==panel)&(pam.history==h)]
                with np.load(f"results/exp49zz{tag}_{panel}_{h}.npz") as r:
                    np.testing.assert_array_equal(r["roots"],c.root)
                    np.testing.assert_array_equal(r["whole"][0,r["indices"]],c.spikes)
                    idx = pd.Index(r["roots"]).get_indexer(g.root)
                    np.testing.assert_array_equal(r["roots"][idx],g.root)
                    np.testing.assert_array_equal(r["whole"][0,r["indices"][idx]],g.spikes)
                    assert r["threshold"]==-45 and r["v"].shape==(1,307,900)
                    samples.append(r["v"][0,idx])
    return np.stack(samples).reshape(2,2,8,5,900)


def audit(v):
    ref = pd.read_csv("docs/49zzdf-summary.csv")
    selected = ref[ref.component=="total"].groupby("root").passed.all()
    assert selected[selected].index.tolist()==PRIMARY and len(selected)==5
    assert v.shape==(2,2,8,5,900) and np.isfinite(v).all() and v.max()<=-45
    rows = []
    for k,tag in enumerate(["bp","bs"]):
        for j,root in enumerate(selected.index):
            a,b = v[k,:,:,j,:]
            delta = a.mean(1)-b.mean(1)
            neg = delta<0
            near = (-45-b.max(1)<=1).sum()
            rows.append([tag,root,root in PRIMARY,a.mean(),b.mean(),a.max(),b.max(),
                         -45-a.max(),-45-b.max(),delta.mean(),neg.sum(),neg[::2].sum(),neg[1::2].sum(),near,
                         delta.mean()<=-.1 and neg.sum()>=7 and min(neg[::2].sum(),neg[1::2].sum())>=3])
    return pd.DataFrame(rows,columns="tag root primary sugar other peak_sugar peak_other gap_sugar gap_other delta n even odd near passed".split())


if __name__=="__main__":
    v = collect()
    d = audit(v)
    print(d.to_string(index=False))
    d.to_csv("docs/49zzdg-results.csv",index=False)
    np.savez_compressed("docs/49zzdg-replay.npz",v=v)
