"""A113. Exact front tarsal force and lever-arm summaries per physics tick."""
import sys
import numpy as np
from leg_asymmetry import Trace, SEEDS, path, simulate, commands

BASE = "docs/phase2-a113-"
# Last axis: count, F, M, mean x, absolute-force centroid x, other F, other M.
class Stance(Trace):
    exp = 113

    def begin(self,n):
        self.raw = np.zeros((n,2,8))

    def contact(self,k,side,gid,x,fy):
        row = self.raw[k,side]
        if gid in self.tarsi:
            row[0] += 1
            row[1] += fy
            row[2] -= x*fy
            row[3] += x
            row[4] += x*abs(fy)
            row[7] += abs(fy)
        else:
            row[5] += fy
            row[6] -= x*fy

    def branch(self,i,*args):
        super().branch(i,*args)
        a = self.raw
        a[:,:,3] /= np.maximum(1,a[:,:,0])
        a[:,:,4] = np.divide(a[:,:,4],a[:,:,7],out=a[:,:,3].copy(),where=a[:,:,7]>0)
        a[:,:,[1,2,5,6]] /= self.weight
        self.out[f"{i}_stance"] = a[:,:,:7].copy()
        # The full A110 traces are already archived. Keep front channels for validation.
        self.out[f"{i}_trace"] = self.out[f"{i}_trace"][:,[0,3],:][:,:,[11,13,17]]


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for history in ("N","H"):
        d = commands(seed,"memory")
        if history=="N":
            d["target"] = 0.
            d["clear_turn"] = False
        output = {}
        simulate(seed,"memory",113,d,probe=Stance(seed,history,{},output))
        np.savez_compressed(path(113,seed,history),**output)
