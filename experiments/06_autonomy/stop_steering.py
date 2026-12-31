"""A102. Separate unavailable walking drive from a contrast-induced stop."""
import numpy as np
import pandas as pd
from burst import commands, schedule, SEEDS

BASE = "docs/phase2-a102-"
STATES = ("upstream","block_only","walking")


def analyze():
    turns = pd.read_csv("docs/phase2-a100-turns.csv").set_index(["seed","epoch"])
    windows,rows = [],[]
    with np.load("docs/phase2-a100-body.npz") as f:
        for seed in SEEDS:
            d = commands(seed,"memory").iloc[1:]
            c = f[f"{seed}_control"]
            np.testing.assert_array_equal(d.walking,c[:,3])
            np.testing.assert_array_equal(d.baseline & ~d.block,d.walking)
            u = 0.
            endpoints = []
            for r in d.itertuples():
                if r.clear_turn:
                    u = 0.
                for _ in range(500):
                    u += (r.target-u)*.0001/.1
                endpoints.append(u)
            w = d.walking.to_numpy(dtype=bool)
            np.testing.assert_allclose(np.array(endpoints)[w],c[w,1],atol=1e-8,rtol=0)
            for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
                ref = turns.loc[(seed,j)]
                assert side==ref.side and 50*w[i:z].sum()==ref.walking_ms
                group = d.iloc[i:z]
                state = np.where(~group.baseline,"upstream",np.where(group.block,"block_only","walking"))
                signed = side*np.array(endpoints[i:z])
                row = dict(seed=seed,epoch=j,side=side,correct=ref.correct)
                for k,s,v,b in zip(range(i,z),state,signed,group.block):
                    windows.append([seed,j,side,ref.correct,k,s,v,b])
                for s in STATES:
                    a = signed[state==s]
                    good = (state==s)&(signed>=.1)
                    row[s+"_positive"] = a[a>0].sum()
                    row[s+"_negative"] = a[a<0].sum()
                    row[s+"_count"] = good.sum()
                    row[s+"_pair"] = (good[1:]&good[:-1]).any()
                row["net"] = signed[w[i:z]].sum()
                rows.append(row)
    t = pd.DataFrame(rows)
    assert len(t)==135 and (t.net>0).sum()==117
    gates = []
    for s in STATES[:2]:
        hit = t[t[s+"_count"]>=2]
        miss = hit[~hit.correct]
        left,right = (miss.side==1).sum(),(miss.side==-1).sum()
        pairs = miss[s+"_pair"].sum()
        passed = len(miss)>=8 and min(left,right)>=3 and miss.seed.nunique()>=5 and pairs>=5
        gain = t[~t.correct & (t.net<=0) & (t.net+t[s+"_positive"]>0)]
        gates.append([s,len(miss),left,right,miss.seed.nunique(),pairs,hit.correct.sum(),
                      hit.loc[hit.correct,s+"_pair"].sum(),passed,len(gain),(gain.side==1).sum(),
                      (gain.side==-1).sum(),passed and len(gain)>=5 and gain.side.nunique()==2])
    return dict(turns=t,windows=pd.DataFrame(windows,columns="seed epoch side correct window state signed block".split()),
                gates=pd.DataFrame(gates,columns="state misses left right histories pairs correct correct_pairs coverage gains gain_left gain_right advance".split()))


if __name__=="__main__":
    frames = analyze()
    for name,v in frames.items():
        v.to_csv(BASE+name+".csv",index=False)
    print(frames["gates"].to_string(index=False))
    print(frames["windows"].groupby(["correct","state","block"]).size())
