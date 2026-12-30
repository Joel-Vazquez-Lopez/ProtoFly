"""Recompute the A39 decision from event times without the primary scoring helpers."""
import numpy as np
import pandas as pd
from matched import groups, SEEDS as ORDERS
from replication import audit, SEEDS


def recount(seed,gain,population=None,sequence="a39"):
    g = groups(ORDERS[(seed-1)%2])
    tag = sequence if population is None else f"a46-{population}-{sequence}"
    if population=="mixed":
        tag = f"a47-{sequence}"
    scope = {None:3395,"ALLN":429,"ALPN":685,"mixed":1114}[population]
    with np.load(f"docs/phase2-{tag}-{seed}-{gain}.npz") as f:
        t,r = f["t"],f["root"]
        assert f["gain"]==gain and f["scope"]==scope and np.all(np.diff(t)>=0)
        assert not f["applied"][80:].any()
    def train(root):
        return np.histogram(t[r==root],bins=np.arange(141)*500)[0]
    a,b = map(train,g["DNg100"][0][0])
    l,h = map(train,g["DNa02"][0][0])
    walking = np.zeros(140,dtype=bool)
    for k,n in enumerate(a+b):
        if n>=4:
            walking[k] = True
        elif k and walking[k-1]:
            walking[k] = n>=2 or a[k-1]+b[k-1]>=2
    when = next((k-79 for k in range(80,140) if walking[k]),-1)
    y = np.clip(.4*(l-h),-1,1)
    left,right,weak_r,weak_l = [sum(y[k:k+10]) for k in (30,40,60,70)]
    if (seed%2==0) != (sequence=="a42"):
        left,right,weak_l,weak_r = right,left,weak_r,weak_l
    result = dict(air=sum(walking[10:30]),before=sum(walking[70:80]),first_bin=when,
                post1=sum(walking[80:100]),post2=sum(walking[100:120]),post3=sum(walking[120:]),
                left=left,right=right,weak_l=weak_l,weak_r=weak_r,final_forward=sum((a+b)[120:]))
    if population:
        result["forward"] = result.pop("final_forward")
        result["cue_walking"] = sum(walking[30:50])
    return result


def test_replication():
    d,result = audit()
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/phase2-a39-summary.csv"),check_dtype=False,
                                  check_exact=False,atol=1e-8,rtol=1e-10)
    passes = [0,0]
    for seed in SEEDS:
        for gain in [0,.25]:
            v = recount(seed,gain)
            row = d[(d.seed==seed)&(d.gain==gain)].iloc[0]
            for k,x in v.items():
                np.testing.assert_allclose(row[k],x,atol=1e-9)
            if not gain:
                ref = v
        control = ref["left"]-ref["right"]
        ok = (v["air"]>=12 and v["before"]==0 and 1<=v["first_bin"]<=20 and v["post3"]>=16
              and v["post3"]>=ref["post3"]+10 and v["left"]>0>v["right"]
              and (control<=0 or v["left"]-v["right"]>=.75*control))
        assert ok==row.strict
        passes[seed%2] += int(ok)
    assert result==(sum(passes)>=6 and min(passes)>=3)


def test_diagnostics():
    from diagnose import diagnostics
    for name,d in zip(["failures","cues","windows"],diagnostics()):
        pd.testing.assert_frame_equal(d,pd.read_csv(f"docs/phase2-a40-{name}.csv"),check_dtype=False,
                                      check_exact=False,atol=1e-8,rtol=1e-10)


def test_central():
    from central_report import audit as central_audit
    d,_ = central_audit()
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/phase2-a41-summary.csv"),check_dtype=False,
                                  check_exact=False,atol=1e-8,rtol=1e-10)


def test_crossover():
    from crossover_report import audit as crossover_audit
    d,_,_ = crossover_audit()
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/phase2-a42-summary.csv"),check_dtype=False,
                                  check_exact=False,atol=1e-8,rtol=1e-10)


def test_paired_signal():
    from paired_signal import audit as paired
    pd.testing.assert_frame_equal(paired(),pd.read_csv("docs/phase2-a43-summary.csv"),check_dtype=False,
                                  check_exact=False,atol=1e-8,rtol=1e-10)


def test_lateral_trace():
    from signal_report import audit as lateral
    for name,d in zip(["rates","paired"],lateral()):
        pd.testing.assert_frame_equal(d,pd.read_csv(f"docs/phase2-a44-{name}.csv"),check_dtype=False,
                                      check_exact=False,atol=1e-8,rtol=1e-10)


def test_local_adaptation():
    from local_report import audit as local_audit
    d,gates = local_audit()
    assert pd.api.types.is_numeric_dtype(d["ge"])
    for name,frame in [("summary",d),("gates",gates)]:
        pd.testing.assert_frame_equal(frame,pd.read_csv(f"docs/phase2-a45-{name}.csv"),check_dtype=False,
                                      check_exact=False,atol=1e-8,rtol=1e-10)
    # Verify the paired weak slots independently of the table's left/right indexing.
    slots = {}
    for row in d.itertuples():
        left_first = (row.seed%2==1)==(row.sequence=="a39")
        for idx,c in enumerate([row.weak_r<0,row.weak_l>0] if left_first else [row.weak_l>0,row.weak_r<0]):
            slots.setdefault((row.seed,idx),[]).append(c)
    assert len(slots)==16 and all(len(x)==2 for x in slots.values())
    assert gates.set_index("criterion").loc["weak_slots","observed"]==sum(map(all,slots.values()))


def test_populations():
    check_scopes("a46",["ALLN","ALPN"])


def test_mixed():
    check_scopes("a47",["mixed"])


def check_scopes(tag,names):
    from populations import audit as scopes
    d,gates = scopes(names)
    for name,frame in [("summary",d),("gates",gates)]:
        pd.testing.assert_frame_equal(frame,pd.read_csv(f"docs/phase2-{tag}-{name}.csv"),check_dtype=False,
                                      check_exact=False,atol=1e-8,rtol=1e-10)
    assert len(d)==16*len(names) and not d.duplicated(["population","sequence","seed"]).any()
    for pop,part in d.groupby("population"):
        weak = {}
        for row in part.itertuples():
            v = recount(row.seed,.25,pop,row.sequence)
            for k,x in v.items():
                np.testing.assert_allclose(getattr(row,k),x,atol=1e-9)
            left_first = (row.seed%2==1)==(row.sequence=="a39")
            correct = [round(v["weak_l"],8)>0,round(v["weak_r"],8)<0]
            weak[row.seed,row.sequence] = correct[::-1] if left_first else correct
        total = sum(a and b for seed in SEEDS for a,b in zip(weak[seed,"a39"],weak[seed,"a42"]))
        assert total==gates[(gates.population==pop)&(gates.criterion=="weak_slots")].observed.item()
