"""Reseed only at contact to compare panel effects with input noise."""
from importlib import import_module
from pathlib import Path
import sys
import numpy as np
import pandas as pd

di = import_module("49zzdi_onset")
dh = di.dh
PATH = Path("docs/49zzdj-schedule.csv")


def schedule(freeze=False):
    d = pd.DataFrame([[tag,h,508101+100*i+h] for i,tag in enumerate(dh.TAGS) for h in range(8)],
                     columns=["tag","history","seed"])
    assert d.seed.nunique()==16
    if freeze:
        for path in Path("docs").glob("49*-*.csv"):
            if "seed" in pd.read_csv(path,nrows=0).columns:
                assert not d.seed.isin(pd.read_csv(path,usecols=["seed"]).seed).any(),path
        d.to_csv(PATH,index=False,mode="x")
    else:
        pd.testing.assert_frame_equal(d,pd.read_csv(PATH))
    return d


if __name__=="__main__" and sys.argv[1:]==["--freeze"]:
    print(schedule(True))


def collect():
    manifest = schedule().set_index(["tag","history"])
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    bn = import_module("49zzbn_balanced")
    panels = {k:bn.subtype_roots(k) for k in dh.PANELS}
    rows = []
    for tag in dh.TAGS:
        for h in range(8):
            for panel in dh.PANELS:
                with np.load(f"results/exp49zzdj_49zz{tag}_{panel}_{h}.npz") as r:
                    np.testing.assert_array_equal(roots[r["indices"]],r["roots"])
                    assert r["seed"]==manifest.loc[(tag,h),"seed"]
                    if panel=="LB3c":
                        before,pose,contact = r["before"],r["pose"],r["contact"]
                    else:
                        np.testing.assert_array_equal(before,r["before"])
                        np.testing.assert_array_equal(pose,r["pose"])
                        np.testing.assert_array_equal(contact,r["contact"])
                    ids = roots[r["cells"]]
                    keep = np.isin(ids,np.r_[r["roots"],di.CB,panels[panel]])
                    rows.append(pd.DataFrame(dict(tag=tag,panel=panel,history=h,root=ids[keep],tick=r["times"][keep])))
    return pd.concat(rows,ignore_index=True)


def evaluate(events):
    schedule()
    extra = pd.read_csv("docs/49zzdi-events.csv")
    pd.testing.assert_frame_equal(di.evaluate(extra),pd.read_csv("docs/49zzdi-overlap.csv"))
    original = pd.concat([pd.read_csv("docs/49zzdh-events.csv"),extra.drop(columns="sensor")],ignore_index=True)
    pam = pd.Index(pd.read_csv("docs/49zzbp-pam.csv").root.unique())
    assert len(pam)==307 and not events.duplicated().any() and events.tick.between(0,9999).all()
    rows,contacts = [],[]
    for tag in dh.TAGS:
        for h in range(8):
            vectors = {}
            totals,changed = [],[]
            for panel in dh.PANELS:
                for run,data in enumerate([original,events]):
                    g = data[(data.tag==tag)&(data.history==h)&(data.panel==panel)]
                    idx = pam.get_indexer(g.root)
                    cb = g.root.isin(di.CB)
                    sensor = g[(idx<0)&~cb]
                    late = sensor[sensor.tick>=1000].groupby("root").size()
                    assert len(late)==12 and late.min()>0
                    seq = set(zip(sensor.root,sensor.tick))
                    if run==0:
                        baseline = seq
                    else:
                        assert set(late.index)=={x for x,t in baseline}
                        totals.append(late.sum())
                        changed.append(seq!=baseline)
                    x = np.zeros((307,10),int)
                    np.add.at(x,(idx[idx>=0],g.tick.to_numpy()[idx>=0]//1000),1)
                    y = np.bincount(g.loc[cb,"tick"]//1000,minlength=10)
                    counts = [(g.root.eq(root)&g.tick.ge(1000)).sum() for root in di.CB]
                    contacts.append([tag,h,panel,run,late.sum(),late.min(),*counts,(min(counts)>=2)==(panel=="LB3c")])
                    vectors[panel,run] = [x.sum(0),x,y]
            assert totals[0]==totals[1] and any(changed)
            for i,label in enumerate(["population","cells","CB0573"]):
                a,b,c,d = [vectors[p,r][i] for p in dh.PANELS for r in range(2)]
                across = (abs(a-c).sum()+abs(b-d).sum())/2
                within = (abs(a-b).sum()+abs(c-d).sum())/2
                rows.append([tag,h,label,across,within,across-within])
    g = pd.DataFrame(rows,columns="tag history group panel noise difference".split())
    c = pd.DataFrame(contacts,columns="tag history panel run sensory minimum left right correct".split())
    summary = []
    for (tag,label),part in g.groupby(["tag","group"]):
        ok = part.difference.to_numpy()>0
        even,odd = ok[::2].sum(),ok[1::2].sum()
        summary.append([tag,label,part.panel.mean(),part.noise.mean(),part.difference.mean(),
                        ok.sum(),even,odd,part.difference.mean()>0 and ok.sum()>=7 and min(even,odd)>=3])
    return g,c,pd.DataFrame(summary,columns="tag group panel noise difference wins even odd passed".split())


if __name__=="__main__" and len(sys.argv)==1:
    events = collect()
    g,c,s = evaluate(events)
    print(s.to_string(index=False))
    print(c.groupby(["tag","run","panel"]).correct.sum())
    print(c[~c.correct])
    for name,d in [("events",events),("distances",g),("contacts",c),("summary",s)]:
        d.to_csv(f"docs/49zzdj-{name}.csv",index=False)
