"""A44. Collect actual emitted lateral sensory signals in exact reruns."""
import sys
import pandas as pd
import numpy as np
from recovery import simulate
from matched import TYPES

SLOTS = {639001:70,639002:60,639003:60}
BASE = "docs/phase2-a44-"


def save_trace(seed,tag,roots,r,t,orns,nl,g):
    path = "../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv"
    ann = pd.read_csv(path,sep="\t",usecols=["root_id","cell_class","side"])
    ann = ann[(ann.cell_class=="ALPN")&ann.root_id.isin(roots)]
    sets = {"orn_l":orns[:nl],"orn_r":orns[nl:]}
    for side in ["left","right"]:
        sets["pn_"+side[0]] = ann.loc[ann.side==side,"root_id"].to_numpy()
    arrays = {}
    for key,ids in sets.items():
        assert len(ids)>0
        arrays[key] = np.bincount(t[np.isin(r,ids)]//500,minlength=140)
        arrays[key+"_size"] = len(ids)
    edges = pd.read_csv("docs/phase2-a04-inputs.csv")
    mask = np.isin(r,np.r_[edges.pre_root_id.unique(),g["DNa02"][0][0]])
    np.savez_compressed(BASE+str(seed)+"-"+tag+".npz",root=r[mask],t=t[mask],**arrays)
    print(seed,tag,len(t),flush=True)


if __name__=="__main__":
    tag = sys.argv[1]
    assert tag in ("a39","a42")
    for seed in SLOTS:
        simulate(seed,[.25],tag,trace44=True)
