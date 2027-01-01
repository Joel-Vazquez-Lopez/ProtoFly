"""A112. Tarsal contact latches a smooth release for each front foot."""
import sys
import numpy as np
from front_placement import Placement, commands, simulate, path, SEEDS

BASE = "docs/phase2-a112-"


def gain(ticks,release):
    rise = (ticks-200)/100
    fall = (release+100-ticks)/100
    x = np.clip(np.minimum(rise,fall),0,1)
    return x*x*(3-2*x)


class ContactRelease(Placement):
    exp = 112

    def feedback_pattern(self,size,signs):
        self.walked = 0
        self.latches = [None]*len(self.plans)
        self.feedback = np.zeros((size*50,0))
        self.pattern = np.zeros((size,500,self.n))
        self.signs = signs
        for k,(_,_,_) in enumerate(self.plans):
            self.update(k,1000)
        return self.pattern

    def update(self,k,release):
        leg,ix,v = self.plans[k]
        ticks = np.arange(1,(len(self.pattern)-k)*500+1)
        u = gain(ticks,release)
        self.pattern[k:].reshape(-1,self.n)[:,ix] = self.signs[leg//3]*np.outer(u,v)

    def read(self):
        super().read()
        if self.prepare or self.tick%10 or self.signs==(0,0):
            return
        ms = self.tick//10-1
        if ms==0:
            self.feedback = np.zeros((len(self.trace),len(self.plans),3))
        for k,(leg,ix,v) in enumerate(self.plans):
            age = self.walked-50*k
            if self.walked:
                last = self.pattern.reshape(-1,self.n)[self.walked*10-1,ix]
            else:
                last = np.zeros_like(v)
            if self.walk_now:
                last = self.pattern.reshape(-1,self.n)[self.walked*10+9,ix]
            # Read the actual command before modifying the future pulse.
            scale = self.signs[leg//3]*np.dot(last,v)/np.dot(v,v)
            end = age+int(self.walk_now)
            if self.latches[k] is None and age>=40:
                hit = self.trace[ms,leg,11]>0
                if hit or end>=100:
                    self.latches[k] = (end,1 if hit else 2)
                    self.update(k,end*10)
            release,reason = self.latches[k] or (-1,0)
            self.feedback[ms,k] = scale,release,reason
        self.walked += int(self.walk_now)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for history in ("N","H"):
        d = commands(seed,"memory")
        if history=="N":
            d["target"] = 0.
            d["clear_turn"] = False
        output = {}
        simulate(seed,"memory",112,d,probe=ContactRelease(seed,history,{},output))
        np.savez_compressed(path(112,seed,history),**output)
