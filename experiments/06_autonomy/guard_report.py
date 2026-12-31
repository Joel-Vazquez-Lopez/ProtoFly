"""A72 matched traces and restart-specific guard audit."""
import numpy as np
from handover_report import publish
from pause_guard import MODES, SEEDS, path, commands


def command(seed, mode):
    return commands(seed)


def prefixes():
    with np.load("docs/phase2-a66-original.npz") as f:
        for seed in SEEDS:
            d = commands(seed)
            idx = np.flatnonzero(d.walking!=d.baseline)
            stop = idx[0]-1 if len(idx) else 240
            with np.load(path(72,seed,"pause")) as p, np.load(path(72,seed,"guard")) as g:
                np.testing.assert_allclose(p["poses"][:stop+1],f[f"{seed}_original_poses"][:stop+1],atol=1e-7,rtol=0)
                changes = g["restarts"][g["restarts"][:,4]==500]
                end = int(changes[0,0]) if len(changes) else 12000
                np.testing.assert_allclose(g["up"][:end],p["up"][:end],atol=1e-7,rtol=0)


if __name__=="__main__":
    prefixes()
    publish(72,MODES,command)
