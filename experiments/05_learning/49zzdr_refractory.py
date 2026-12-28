"""Controls separating receptor refractory settings and tonic walking drive."""
from importlib import import_module
import numpy as np
import pandas as pd

dq = import_module("49zzdq_withdrawal")
ARMS = ["off","restored","no-walk","no-walk-restored"]


def bpn_ids(roots):
    from protofly.connectome.known_neurons import BOLT_PROTOCEREBRAL_NEURONS
    present = set(roots)
    return np.searchsorted(roots,[r for group in BOLT_PROTOCEREBRAL_NEURONS.values()
                                  for side in ["left","right"] for r in group[side] if r in present])


class Control:
    def __init__(self,brain,roots,arm):
        from brian2 import PoissonGroup
        self.arm = arm
        self.bpn = bpn_ids(roots)
        self.sensory = np.r_[np.flatnonzero(dq.dp.stimulated(roots)),
                             np.searchsorted(roots,import_module("49zzbn_balanced").subtype_roots("LB3c"))]
        assert len(np.unique(self.sensory))==1509
        assert not np.intersect1d(self.sensory,self.bpn).size
        np.testing.assert_array_equal(brain.walk_links.j[:],self.bpn)
        self.groups = [obj for obj in brain.net.objects if isinstance(obj,PoissonGroup)]
        assert len(self.groups)==5 and brain.walk_pg in self.groups

    def cold_start(self,brain,edges,sd):
        from brian2 import Hz,ms,mV,seed
        brain.net.restore("start")
        edges.apply()
        seed(sd)
        for group in self.groups:
            group.rates = 0*Hz
        brain.neurons.rfc = brain.DEFAULT_PARAMS["t_rfc"]
        np.testing.assert_allclose(brain.neurons.rfc[:]/ms,2.2)
        np.testing.assert_allclose(brain.neurons.v[:]/mV,-52.)
        np.testing.assert_allclose(brain.neurons.g[:]/mV,0.)
        assert not len(brain.mon.i)
        brain.net.run(3000*ms)
        assert not len(brain.mon.i)
        return len(brain.mon.i)

    def apply(self,brain):
        from brian2 import Hz,ms
        before = np.asarray(brain.neurons.rfc[:]/ms)
        expected = np.full(len(before),2.2)
        expected[self.sensory] = expected[self.bpn] = 0
        np.testing.assert_allclose(before,expected)
        np.testing.assert_allclose(brain.walk_pg.rates[:]/Hz,50)
        if self.arm.endswith("restored") or self.arm in ("cold","interrupt","corrected"):
            brain.neurons.rfc[self.sensory] = brain.DEFAULT_PARAMS["t_rfc"]
            expected[self.sensory] = 2.2
        if self.arm in ("cold","interrupt","corrected"):
            brain.neurons.rfc[self.bpn] = brain.DEFAULT_PARAMS["t_rfc"]
            expected[self.bpn] = 2.2
        if self.arm.startswith("no-walk") or self.arm in ("cold","interrupt","corrected"):
            brain.walk_pg.rates = 0*Hz
        after = np.asarray(brain.neurons.rfc[:]/ms)
        np.testing.assert_allclose(after,expected)
        for group in self.groups:
            desired = 50 if group is brain.walk_pg and self.arm=="restored" else 0
            np.testing.assert_allclose(group.rates[:]/Hz,desired)
        return np.array([len(self.bpn),(before==0).sum(),(after==0).sum(),brain.walk_pg.rates[0]/Hz])


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    ids = np.searchsorted(roots,dq.dn.targets())
    groups = {str(roots[i]):np.array([i]) for i in ids}
    groups.update(olfactory=np.flatnonzero(dq.dp.stimulated(roots)),
                  component=np.flatnonzero(np.isin(roots,pd.read_csv("docs/49zzdp-members.csv").root)),
                  leaders=ids[:4],pam=ids[4:12],cb=ids[12:],bpn=bpn_ids(roots),brain=np.arange(len(roots)))
    rows,controls = [],[]
    for tag in ["bp","bs"]:
        for h in range(8):
            name = f"49zz{tag}_LB3c_{h}.npz"
            with np.load(f"results/exp49zzdn_{name}") as f:
                pre = np.bincount(f["cells"],minlength=len(roots))
            for arm,series in zip(ARMS,["dq","dr","ds","ds"]):
                with np.load(f"results/exp49zz{series}_{arm}_{name}") as r:
                    times,cells = r["times"],r["cells"]
                    assert (r["rates"]==0).all()
                    if arm=="off":
                        pose,contact = r["pose"],r["contact"]
                        old_t,old_c = times,cells
                        settings = [len(groups["bpn"]),len(groups["bpn"])+1509,len(groups["bpn"])+1509,50]
                    else:
                        np.testing.assert_array_equal(pose,r["pose"])
                        np.testing.assert_array_equal(contact,r["contact"])
                        settings = r["settings"]
                    same = np.array_equal(old_t,times) and np.array_equal(old_c,cells)
                    controls.append([tag,h,arm,*settings,same])
                    y = np.bincount(cells.astype(int)*10+times//1000,minlength=10*len(roots)).reshape(-1,10)
                    last = np.full(len(roots),-1)
                    np.maximum.at(last,cells,times)
                    for key,m in groups.items():
                        rows.append([tag,h,arm,key,pre[m].sum(),last[m].max(),*y[m].sum(0)])
    return (pd.DataFrame(rows,columns=["tag","history","arm","group","before","last_tick",*dq.BINS]),
            pd.DataFrame(controls,columns="tag history arm bpn zeros_before zeros_after rate same".split()))


def audit(d,c):
    assert len(c)==64 and not c.duplicated(["tag","history","arm"]).any()
    assert c.bpn.nunique()==1 and (c.zeros_before==c.bpn+1509).all()
    assert (c.zeros_after==c.bpn+1509*(~c.arm.str.endswith("restored"))).all()
    assert (c.rate==50*(~c.arm.str.startswith("no-walk"))).all()
    ref = pd.read_csv("docs/49zzdq-bins.csv").query("arm=='off'").reset_index(drop=True)
    pd.testing.assert_frame_equal(d[(d.arm=="off")&~d.group.isin(["brain","bpn"])][ref.columns].reset_index(drop=True),ref)
    assert d.last_tick.between(-1,9999).all()
    for j,key in enumerate(dq.BINS):
        assert d.loc[d.last_tick//1000==j,key].gt(0).all()
        assert d.loc[d.last_tick<1000*j,key].eq(0).all()
    def reliable(q):
        return q.sum()>=7 and min(q[::2].sum(),q[1::2].sum())>=3
    rows = []
    for (tag,key),g in d.groupby(["tag","group"]):
        totals = {}
        for arm in ARMS:
            a = g[g.arm==arm].sort_values("history")
            assert a.history.tolist()==list(range(8))
            if arm=="off":
                b = a.before.to_numpy()
            np.testing.assert_array_equal(b,a.before)
            z = a[dq.BINS[5:]].sum(axis=1).to_numpy()
            totals[arm] = z
            control = totals["restored" if arm=="no-walk-restored" else "off"]
            ok = (z>0)&(2*z>=b)
            loss = 2*z<control
            rows.append([tag,key,arm,b.sum(),z.sum(),control.sum(),ok.sum(),loss.sum(),
                         reliable(ok),reliable((control>0)&(2*control>=b)) and reliable(loss)])
    return pd.DataFrame(rows,columns="tag group arm before final control retained lost persistent dependent".split())


if __name__=="__main__":
    d,c = collect()
    s = audit(d,c)
    print(c.groupby("arm").same.sum())
    print(s[s.group.isin(map(str,dq.dn.targets()[:4]))].to_string(index=False))
    print(s[~s.group.str.isdigit()].pivot(index=["tag","group"],columns="arm",values="final"))
    for name,g in [("bins",d),("controls",c),("summary",s)]:
        g.to_csv(f"docs/49zzds-{name}.csv",index=False)
