"""Direct and one-intermediate positive paths from CB0631 to PAM partners."""
from importlib import import_module

import numpy as np
import pandas as pd

hf = import_module("49zzhf_pam11")
hd = hf.hd
read = hd.gz.read
RELAY = 720575940623282985


def audit(ids,events,lengths):
    e = pd.concat([read(k+"-sources") for k in ["hb","hc"]],ignore_index=True)
    links = read("ha-edges").query("weight>0")
    pam = read("fs-cells").root
    assert len(pam)==307 and not pam.isin([hd.ROOT]).any()
    assert not read("fy-plastic").kc.isin([hd.ROOT]).any()
    assert not read("fy-plastic").mbon.isin(links.target).any()
    first = e[(e.source==hd.ROOT)&(e.weight>0)&~e.target.isin(pam)&(e.target!=hd.ROOT)]
    paths = first.merge(links,left_on="target",right_on="source")
    assert len(paths)==1 and paths.target_x.item()==RELAY and not paths.plastic.item()
    direct = links[links.source==hd.ROOT]
    assert len(direct)==1 and direct.target.item()==hf.PAM
    end = paths.target_y.item()
    assert end!=hf.PAM and paths.weight_x.item()==10 and paths.weight_y.item()==6
    edges = e[e.target==RELAY]
    assert not edges.plastic.any()
    np.testing.assert_array_equal(ids,np.union1d(edges.source,[RELAY]))
    w = np.zeros(len(ids))
    j = np.searchsorted(ids,edges.source)
    w[j] = edges.weight
    hc = np.union1d(read("hc-edges").source,import_module("49zzhc_silent").targets())
    with np.load("docs/49zzhc-replay.npz") as f:
        counts = f["counts"][:,np.searchsorted(hc,edges.source)]
    with np.load("docs/49zzhd-replay.npz") as f:
        r = e[e.target==hd.ROOT]
        gain = np.zeros(len(f["ids"]))
        gain[np.searchsorted(f["ids"],r.source)] = r.weight*np.where(r.increase,hf.he.GAIN,1.)
        recorded = hd.gy.split(f["events"],f["lengths"])
    d = read("hf-contacts")[["trial","panel","history","spikes"]].copy()
    rows = []
    for i,(p,q) in enumerate(zip(hd.gy.split(events,lengths),recorded,strict=True)):
        c,t = p.T
        np.testing.assert_array_equal(np.bincount(c,minlength=len(ids))[j],counts[i])
        assert not np.isin(ids[c],[RELAY,hd.ROOT]).any()
        base = np.bincount(t,weights=.275*w[c],minlength=9981)
        u,v = q.T
        out = hf.spikes(np.bincount(v,weights=.275*gain[u],minlength=9981))
        assert len(out)==d.spikes[i]
        signal = .275*paths.weight_x.item()*np.bincount(out[out<9981],minlength=9981)
        rows.append([max(0,hd.filter_kicks(z).max()) for z in [base,signal,base+signal]])
    d[["baseline","alone","combined"]] = rows
    d["new"] = (d.baseline<=7)&(d.combined>7)
    unit = read("hf-summary").upper_bound.iloc[0]/5
    results = []
    pos = d.panel.str.endswith("_c")
    for root in sorted(read("gw-partners").pam.unique()):
        weight = direct.weight.item() if root==hf.PAM else paths.weight_y.item() if root==end else 0
        available = d.combined>7 if root==end else d.spikes>0
        possible = available & (weight*unit>7)
        results.append([root,weight,weight*unit,possible[pos].sum(),possible[~pos].sum(),
                        hd.gy.fs.reliable(possible[pos].to_numpy().reshape(6,8))])
    return d,pd.DataFrame(results,columns="pam weight bound possible_reward possible_control passed".split())


if __name__=="__main__":
    _,data = hd.gy.collect([RELAY])
    d,g = audit(**data)
    print(g[g.weight>0].to_string(index=False))
    print(d.groupby("panel")[["baseline","alone","combined","new"]].max())
    print(d.new.sum())
    d.to_csv("docs/49zzhg-contacts.csv",index=False)
    g.to_csv("docs/49zzhg-summary.csv",index=False)
    np.savez_compressed("docs/49zzhg-replay.npz",**data)
