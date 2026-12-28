"""49zzch. Frozen spike-only comparison. Weights here are readout coefficients."""
from importlib import import_module
import sys
import numpy as np
import pandas as pd

bw = import_module("49zzbw_live")
cg = import_module("49zzcg_proxy")


def load(freeze=False):
    return bw.load(freeze,tag="49zzch",base=503000)


class Proxy:
    def __init__(self,kc_roots,mbon_roots):
        cells = pd.read_csv(cg.SIDES)
        model = pd.read_csv(cg.LOCK,float_precision="round_trip")
        np.testing.assert_array_equal(kc_roots,cells.root_id)
        np.testing.assert_array_equal(mbon_roots,model.feature.iloc[:30].astype("int64"))
        assert model.feature.iloc[30:].tolist()==["KC_left","KC_right"]
        self.beta = model.beta.to_numpy()
        self.left = cells.side.eq("left").to_numpy()
        self.right = cells.side.eq("right").to_numpy()
        assert (self.left^self.right).all()

    def score(self,kc,mbon):
        return float(np.r_[mbon,kc[self.left].sum(),kc[self.right].sum()]@self.beta)


def reconstruct(df,a,scores):
    coeff = pd.read_csv(cg.LOCK,float_precision="round_trip").beta.to_numpy()
    side = pd.read_csv(cg.SIDES).side.to_numpy()
    cols = [a["diag"][:,:,1:]]+[a["obs"][:,:,side==label].sum(2,keepdims=True) for label in ["left","right"]]
    proxy = np.concatenate(cols,axis=2)@coeff
    mask = df.policy.to_numpy()==1
    scores[mask] = proxy[mask]
    return scores


if __name__=="__main__":
    if sys.argv[1:]==["--freeze"]:
        print(load(True).groupby("history").head(1))
    else:
        bw.paired.report("49zzch",load,bw.audit_contacts,reconstruct)
