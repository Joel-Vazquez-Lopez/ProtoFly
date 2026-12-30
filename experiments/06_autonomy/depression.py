"""A49. Local short-term depression confined to four direct inhibitory connections."""
from pathlib import Path
import sys
import numpy as np
from recovery import simulate, GE
from adapt_screen import F
from replication import SEEDS


def replace_direct(n,s,c,expected):
    import brian2 as b
    from protofly.neural.lif import DEFAULT_PARAMS
    idx = np.flatnonzero(c.pre_root_id.isin(GE)&c.post_root_id.isin(F))
    e = c.iloc[idx]
    assert len(e)==4 and set(zip(e.pre_root_id,e.post_root_id))=={(i,j) for i in GE for j in F}
    assert (e.sign==-1).all()
    np.testing.assert_array_equal(s.i[idx],e.pre_index)
    np.testing.assert_array_equal(s.j[idx],e.post_index)
    np.testing.assert_allclose(s.w_[:],expected,atol=1e-14,rtol=0)
    d = b.Synapses(n,n,model="""w : volt
    dx/dt = (1-x)/(80*ms) : 1 (event-driven)
    delivered : 1""",on_pre="""g_post += w*x
    delivered += x
    x *= 0.4""",delay=DEFAULT_PARAMS["t_dly"])
    d.connect(i=e.pre_index.to_numpy(),j=e.post_index.to_numpy())
    d.w_[:] = s.w_[idx]
    d.x = 1
    s.w_[idx] = 0
    expected[idx] = 0
    return d


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for tag in ("a39","a42"):
        if not Path(f"docs/phase2-a49-{tag}-{seed}-0.25.npz").exists():
            simulate(seed,[.25],tag,depress=True)
