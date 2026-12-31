"""Cross A81/A83 histories with matched gait phase assignments."""
import numpy as np
import pandas as pd
from phase_fork import panel
from phase_report import audit


def compare():
    with np.load("docs/phase2-a85-forks.npz") as a, np.load("docs/phase2-a86-forks.npz") as b:
        assert set(a.files)==set(b.files)
        for k in a.files:
            if "_native_" in k or k.endswith(("_state","_contacts","_controller")):
                np.testing.assert_array_equal(a[k],b[k])
        data = dict(b)
        abrupt = audit(dict(a))["turns"]
    smooth = audit(data)["turns"]
    keys = ["seed","epoch","side","source"]
    pd.testing.assert_frame_equal(abrupt[keys],smooth[keys])
    d = smooth[keys].copy()
    d["abrupt_fall"] = abrupt.fall
    d["smooth_fall"] = smooth.fall
    d["resolved"] = abrupt.fall & ~smooth.fall
    d["new"] = ~abrupt.fall & smooth.fall
    d["first"] = smooth.shift_first
    d["peak"] = smooth.shift_peak
    d["walking"] = [int(data[f"{r.seed}_{r.source}_{r.start}_native_control"][:,3].sum())
                    for source in (81,83) for r in panel().assign(source=source).sort_values(["seed","epoch"]).itertuples()]
    stats = [("first",d["first"].max(),.01),("peak",d.peak.max(),.10),
             ("falls",d.smooth_fall.sum(),0),("resolved",d.resolved.sum(),14),("new",d.new.sum(),2)]
    gates = pd.DataFrame(stats,columns=["criterion","observed","threshold"])
    gates["passed"] = [v<t if i<2 else v>=t if i==3 else v<=t for i,(_,v,t) in enumerate(stats)]
    return dict(transition=d,checks=gates),smooth,data


def crossed(smooth,data):
    rows = []
    lookup = smooth.set_index(["seed","epoch","source"],verify_integrity=True)
    for r in panel().itertuples():
        a,b = [lookup.loc[r.seed,r.epoch,s] for s in (81,83)]
        diff = (data[f"{r.seed}_83_{r.start}_native_controller"][5]-
                data[f"{r.seed}_81_{r.start}_native_controller"][5])
        assert abs(diff-.05*r.prior)<1e-8 and r.prior%2==1
        assert abs((diff-.05)/.1-round((diff-.05)/.1))<1e-7
        aa,ab,ba,bb = a.native_yaw,a.shift_yaw,b.shift_yaw,b.native_yaw
        phase = .5*((ab-aa)+(bb-ba))
        history = .5*((ba-aa)+(bb-ab))
        assert abs(phase+history-(bb-aa))<1e-10
        stable = a.shift_stable and b.shift_stable
        kind = "unchanged"
        if not stable:
            kind = "unstable"
        elif r.change:
            if (ab>0)==(bb>0) and (ba>0)==(aa>0):
                kind = "phase"
            elif (ab>0)==(aa>0) and (ba>0)==(bb>0):
                kind = "history"
            else:
                kind = "mixed"
        margin = min(abs(x) for x in (aa,ab,ba,bb))>=.05
        rows.append([r.seed,r.epoch,r.side,r.change,diff,aa,ab,ba,bb,stable,kind,margin,phase,history])
    d = pd.DataFrame(rows,columns="seed epoch side change gait_delta aa ab ba bb stable pattern margin phase history".split())
    assert len(d)==43 and (d.change!=0).sum()==9
    return dict(crossed=d)


if __name__=="__main__":
    f,smooth,data = compare()
    for exp,frames in [(86,f),(87,crossed(smooth,data))]:
        for name,d in frames.items():
            d.to_csv(f"docs/phase2-a{exp}-{name}.csv",index=False)
    print(f["checks"])
    print("full subsequent walking", (f["transition"].walking>=2).sum())
    d = frames["crossed"]
    print(d[d.change!=0].round(4).to_string(index=False))
    for side in [0,1,-1]:
        t = d[d.stable & ((d.side==side) | (side==0))]
        print(side,len(t),t.phase.abs().median(),t.history.abs().median(),(t.history.abs()>t.phase.abs()).sum())
