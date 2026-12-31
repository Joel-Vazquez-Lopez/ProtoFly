"""A83 comparisons use the experiment number to distinguish identical steering."""
import pandas as pd
from extra_step import BASE


def paired():
    keys = ["seed","epoch","side","start","end"]
    cols = keys+["walking","correct","signed_yaw","robust"]
    a,b = (pd.read_csv(f"docs/phase2-a{exp}-epochs.csv")[cols] for exp in [81,83])
    p = a.merge(b,on=keys,suffixes=("_memory","_extra"),validate="one_to_one")
    assert len(p)==len(a)==len(b)==151
    p["added"] = p.walking_extra-p.walking_memory
    screen = pd.read_csv(BASE+"screen.csv")
    p = p.merge(screen,on=["seed","epoch","side"],validate="one_to_one")
    assert len(p)==151 and (p.added==p.additions).all()
    p["change"] = p.correct_extra.astype(int)-p.correct_memory.astype(int)
    return p


if __name__=="__main__":
    p = paired()
    p.to_csv(BASE+"paired.csv",index=False)
    r = p[p.epoch>0]
    print(r.groupby("side")[["correct_extra","robust_extra","change"]].sum())
    print(r.change.value_counts())
    print(p[(p.change!=0)|((p.before>0)!=(p.after>0))].to_string(index=False))
    h = pd.read_csv(BASE+"histories.csv")
    g = pd.read_csv(BASE+"gates.csv")
    print(g[~g.passed].to_string(index=False))
    print("full",h.loc[h.full,"seed"].tolist())
    print("pass",g[g.panel=="A59"].passed.all() and r.correct_extra.sum()>=118 and
          r[r.side==1].correct_extra.sum()>=54 and r[r.side==-1].correct_extra.sum()>=59
          and h.full.sum()>=4 and r.change.sum()>=1)
