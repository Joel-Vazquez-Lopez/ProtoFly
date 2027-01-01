"""A115. Compare independent and pooled front-leg load memory."""
import sys
import numpy as np
from load_reflex import Reflex, run

BASE = "docs/phase2-a115-"
ARMS = {"shared":1,"local":1,"sham":0}


class SharedLoad(Reflex):
    exp = 115
    arms = ARMS

    def forces(self,ms):
        if ms==1 or not self.walk[ms-2]:
            self.buffer = np.zeros((50,2))
            self.present = np.zeros((50,2),dtype=bool)
            self.sums = np.zeros(2)
            self.count = np.zeros(2,dtype=int)
        k = ms%50
        self.sums -= self.buffer[k]
        self.count -= self.present[k]
        self.present[k] = self.trace[ms-1,[0,3],11]>0
        self.buffer[k] = np.asarray(super().forces(ms))*self.present[k]
        self.sums += self.buffer[k]
        self.count += self.present[k]
        self.sums[self.count==0] = 0.
        means = self.sums/np.maximum(self.count,1)
        if self.arm=="shared" and self.count.min()>0:
            return [means.mean()]*2
        return means


if __name__=="__main__":
    run(int(sys.argv[1]),SharedLoad)
