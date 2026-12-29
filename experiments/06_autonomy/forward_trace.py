"""A27 decoder ablation and A28 fixed-input walking replay."""
import sys
import numpy as np
import pandas as pd
from arrival import replay
from command_replay import replay as walk
from fresh import HELD,SEEDS,groups,audit
from validation import FeedbackCalibration,BASE,validate

GE = [720575940622161366,720575940620541099]


class Unmodulated(FeedbackCalibration):
    def step(self,left,right,antennal_events_per_cell):
        return super().step(left,right,0.)


def modulation():
    a,_ = audit(Unmodulated,HELD,BASE)
    b,_ = validate()
    a["modulated"] = b.adjusted
    a["contrast_retained"] = a.contrast_ratio/b.contrast_ratio
    return a


def forward():
    edges = pd.read_csv("docs/phase2-a28-inputs.csv")
    assert edges.pre_root_id.isin(GE).sum()==4
    np.testing.assert_allclose(edges.weight_v,edges.sign*edges.syn_count*.000275,atol=1e-14)
    rows = []
    for seed,order in zip(HELD,SEEDS):
        with np.load(f"docs/phase2-a28-{seed}.npz") as f:
            i,t = f["i"],f["t"]
        ge = np.isin(i,edges.loc[edges.pre_root_id.isin(GE),"pre_index"])
        spikes = np.bincount(t[ge]//500,minlength=100)
        for omit in [False,True]:
            combined = np.zeros(100,dtype=int)
            pos,neg = np.zeros(100),np.zeros(100)
            for root in groups(order)["DNg100"][0][0]:
                e = edges[edges.post_root_id==root]
                j = pd.Index(e.pre_index).get_indexer(i)
                use = (j>=0)&(t+18<50000)&~(ge&(t+18>=15000)&omit)
                tick = t[use]+18
                mass = (e.syn_count*e.sign).to_numpy()[j[use]]
                pos += np.bincount(tick//500,mass.clip(min=0),minlength=100)
                neg += np.bincount(tick//500,mass.clip(max=0),minlength=100)
                out = replay(np.bincount(tick,mass*.275,minlength=50000))
                if not omit:
                    with np.load(BASE+str(seed)+".npz") as h:
                        np.testing.assert_array_equal(out,h["t"][h["root"]==root])
                combined += np.bincount(out//500,minlength=100)
            active = walk(combined)
            for name,start,end in [("air",10,30),("strong",30,50),("gap",50,60),("weak",60,80),("return",80,100)]:
                sl = slice(start,end)
                rows.append([seed,omit,name,combined[sl].sum(),(combined[sl]>=4).sum(),active[sl].sum(),
                             spikes[sl].sum(),pos[sl].mean(),neg[sl].mean()])
    return pd.DataFrame(rows,columns="seed omit epoch forward ready active ge positive_per_bin negative_per_bin".split())


if __name__=="__main__":
    tag = sys.argv[1]
    d = {"a27":modulation,"a28":forward}[tag]()
    print(d.round(3).to_string(index=False))
    d.to_csv(f"docs/phase2-{tag}-summary.csv",index=False)
