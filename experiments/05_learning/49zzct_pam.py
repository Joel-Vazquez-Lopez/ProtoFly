"""Fixed anatomical PAM populations on two archived cohorts."""
import numpy as np
import pandas as pd


def evaluate():
    rows = []
    for tag in ["bp","bs"]:
        d = pd.read_csv(f"docs/49zz{tag}-pam.csv")
        c = pd.read_csv(f"docs/49zz{tag}-contacts.csv").set_index(["panel","history"]).sort_index()
        ids = d[["root","cell","side"]].drop_duplicates().sort_values("root",ignore_index=True)
        assert ids.root.is_unique and not ids.isna().any().any()
        if tag=="bp":
            ref = ids
        else:
            pd.testing.assert_frame_equal(ids,ref)
        assert len(c)==16 and len(d)==16*len(ids)
        assert not d.duplicated(["root","history","panel"]).any()
        assert (d.groupby(["panel","history"]).size()==len(ids)).all()
        pd.testing.assert_series_equal(d.groupby(["panel","history"]).spikes.sum(),c.late,check_names=False)
        np.testing.assert_array_equal(c.loc["LB3c"].sensory,c.loc["LB3d"].sensory)
        np.testing.assert_array_equal((c.left>=2)&(c.right>=2),c.index.get_level_values("panel")=="LB3c")
        for (cell,side),g in pd.concat([d,d.assign(side="both")]).groupby(["cell","side"]):
            counts = g.groupby(["history","panel"]).spikes.sum().unstack()
            assert counts.index.tolist()==list(range(8))
            delta = counts.LB3c-counts.LB3d
            for sign in [1,-1]:
                v = sign*delta
                n = (v>0).sum()
                even,odd = (v[::2]>0).sum(),(v[1::2]>0).sum()
                rows.append([tag,cell,side,g.root.nunique(),counts.LB3c.sum(),counts.LB3d.sum(),
                             sign,v.mean(),n,even,odd,v.mean()>=1 and n>=7 and min(even,odd)>=3])
    return pd.DataFrame(rows,columns="tag cell side roots sugar other sign mean positive even odd passed".split())


if __name__=="__main__":
    d = evaluate()
    print(d[d.passed].to_string(index=False))
    for tag,g in d[d.sign==1].groupby("tag"):
        print(tag,len(g),((g.sugar+g.other)==0).sum(),g.positive.max())
        print(g.nlargest(3,"mean").to_string(index=False))
    d.to_csv("docs/49zzct-groups.csv",index=False)
