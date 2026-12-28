"""Score contributions of the second feedback update."""
from importlib import import_module
import numpy as np
import pandas as pd

ck = import_module("49zzck_memory")


def evaluate():
    with np.load("docs/49zzck-replay.npz") as f:
        r = dict(f)
    g,passed = ck.audit(r)
    assert passed
    pd.testing.assert_frame_equal(g,pd.read_csv("docs/49zzck-results.csv"))
    d = pd.read_csv("docs/49zzcj-results.csv").query("arm=='move' and offset==2")
    model = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip")
    side = pd.read_csv("docs/49zzcg-kcs.csv").side.to_numpy()
    cells = pd.read_csv("docs/49zzg-cells.csv")
    np.testing.assert_array_equal(model.feature[:30].astype("int64"),cells.root)
    x = np.concatenate([r["diag"][:,:,1:]]+[r["obs"][:,:,side==s].sum(2,keepdims=True)
                                            for s in ("left","right")],axis=2)
    order = np.repeat(1-2*(d["first"]^d.sugar).to_numpy(),4)
    values = (x[:,0]-x[:,1])*order[:,None]*model.beta.to_numpy()
    np.testing.assert_allclose(values.sum(1),g.margin,rtol=0,atol=1e-7)
    decay,both = values[2::4],values[3::4]
    delta = both-decay
    before,after = g.margin.to_numpy()[2::4],g.margin.to_numpy()[3::4]
    np.testing.assert_allclose(delta.sum(1),after-before,rtol=0,atol=1e-7)
    kind = np.array(cells.cell_type.tolist()+["KC","KC"])
    hemi = np.array(cells.side.tolist()+["left","right"])
    family = np.where(kind=="KC","KC","MBON")
    groups = {}
    for z in [family,np.char.add(np.char.add(family,"_"),hemi),kind,
              np.char.add(np.char.add(kind,"_"),hemi),model.feature.to_numpy()]:
        for label in np.unique(z):
            groups[label] = z==label
    rows = []
    for label,mask in groups.items():
        gain = delta[:,mask].sum(1)
        for initial in [-1,0,1]:
            idx = np.ones(8,bool) if initial<0 else d.initial.to_numpy()==initial
            remove,alone = (after-gain)[idx],(before+gain)[idx]
            rows.append([label,initial,gain[idx].mean(),sum(remove>0),sum(remove==0),
                         sum(alone>0),sum(alone==0)])
    summary = pd.DataFrame(rows,columns="group initial gain removed ties_removed alone ties_alone".split())
    summary = summary.sort_values(["initial","gain"],ascending=[True,False],ignore_index=True)
    features = pd.DataFrame(dict(history=np.repeat(d.history.to_numpy(),32),feature=np.tile(model.feature,8),
                                 cell_type=np.tile(kind,8),side=np.tile(hemi,8),decay=decay.ravel(),
                                 both=both.ravel(),gain=delta.ravel()))
    return summary,features


if __name__=="__main__":
    s,f = evaluate()
    s.to_csv("docs/49zzcl-summary.csv",index=False)
    f.to_csv("docs/49zzcl-features.csv",index=False)
    print(s[(s.initial==-1)&((s.gain.abs()>1e-6)|s.group.isin(["KC","MBON_left","MBON_right"]))].to_string(index=False))
    print(s[s.group.isin(["KC","MBON","MBON_left","MBON_right"])].to_string(index=False))
