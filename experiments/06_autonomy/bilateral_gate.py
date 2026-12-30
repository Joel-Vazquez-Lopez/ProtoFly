"""A51. Experimental modulation from spikes in the preceding sensory window."""
from pathlib import Path
import sys
import numpy as np
from recovery import simulate, GE
from adapt_screen import F
from replication import SEEDS


def install(s,spikes,roots,orns,nl,windows=140):
    import brian2 as b
    pre = np.searchsorted(roots,GE)
    post = np.searchsorted(roots,F)
    idx = np.flatnonzero(np.isin(s.i[:],pre)&np.isin(s.j[:],post))
    initial = np.array(s.w_[idx])
    assert len(idx)==4 and (initial<0).all()
    receptor = np.searchsorted(roots,orns)
    previous = np.zeros(len(orns),dtype=int)
    history = []

    @b.network_operation(dt=50*b.ms,when="start")
    def update():
        current = spikes.count[receptor]
        diff = current-previous
        previous[:] = current
        l,r = diff[:nl].mean(),diff[nl:].mean()
        scale = 1.
        if l+r>=1:
            scale -= .98*np.clip((abs(l-r)/(l+r)-.25)/.25,0,1)
        s.w_[idx] = initial*scale
        history.append(np.array(s.w_[idx]))

    def record(r,t):
        assert len(history)==windows
        return dict(weights=np.array(history),initial=initial,pre=roots[s.i[idx]],post=roots[s.j[idx]],
                    left_ticks=t[np.isin(r,orns[:nl])],right_ticks=t[np.isin(r,orns[nl:])])
    return update,record


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for tag in ("a39","a42"):
        if not Path(f"docs/phase2-a51-{tag}-{seed}-0.25.npz").exists():
            simulate(seed,[.25],tag,bilateral=True)
