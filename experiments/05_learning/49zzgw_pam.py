"""Direct PAM contacts and shared KC coverage of both right MBON07 cells."""
from importlib import import_module

import pandas as pd


def audit():
    def read(name):
        return pd.read_csv("docs/49zz"+name+".csv")
    ids = import_module("49zzgg_live").selected(pair_live=True)
    e = read("fy-edges")
    p = read("fy-plastic")
    refs = read("gb-targets").set_index("root")
    cells = read("fs-cells").drop(columns="silent").rename(columns={"root":"pam"})
    labels = read("ge-labels").rename(columns={"root_id":"pam"})
    d = e[e.target.isin(ids)].merge(cells,on="pam",validate="m:1").merge(labels,on="pam",validate="m:1")
    assert len(d)==e.target.isin(ids).sum()
    for stage in ["input","cross","fire"]:
        d[stage+"_total"] = d.filter(regex="^"+stage+"_(A_c|B_c|full_c|A_d|B_d|full_d|omit)$").sum(1)
    w = d[d.signed>0].pivot(index="pam",columns="target",values="signed")
    common = w.dropna()
    leaders = [common.min(axis=1).idxmax()] if len(common) else w.idxmax().tolist()
    d["leader"] = d.pam.isin(leaders)
    rows = []
    for target,q in d.groupby("target"):
        kc = set(p.loc[p.mbon==target,"kc"])
        shared,active,selective = set(),set(),set()
        for i,v in q.iterrows():
            links = e[(e.pam==v.pam)&e.target.isin(kc)]
            d.loc[i,"raw_kcs"] = len(links)
            both = set(links.loc[links.signed>0,"target"]) if v.signed>0 else set()
            d.loc[i,"shared_kcs"] = len(both)
            shared.update(both)
            if v.fire_total:
                active.update(both)
            if v.fire_selective:
                selective.update(both)
        pos = q[q.signed>0]
        n = (pos.fire_total>0).sum()
        assert len(pos)==refs.loc[target,"partners"] and n==refs.loc[target,"active"]
        rows.append([target,len(kc),len(q),len(pos),len(common),n,pos.fire_selective.sum(),
                     len(shared),len(active),len(selective),pos.fire_selective.any()])
    return d,pd.DataFrame(rows,columns="target pairs raw positive common firing selective shared active_pairs selective_pairs passed".split())


if __name__=="__main__":
    d,s = audit()
    print(s.to_string(index=False))
    print(d[d.leader].to_string(index=False))
    d.to_csv("docs/49zzgw-partners.csv",index=False)
    s.to_csv("docs/49zzgw-summary.csv",index=False)
