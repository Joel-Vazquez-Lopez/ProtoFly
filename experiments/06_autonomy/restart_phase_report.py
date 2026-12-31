"""Reconstruct phase switches independently and compare both continuous rules."""
from sensory_phase_report import audit, switches, SEEDS, load, np, pd
from restart_phase import trace

BASE = "docs/phase2-a90-"


def restricted(seed):
    x,side = switches(seed)
    d = trace(seed)
    walking = d.walking.to_numpy()[1:]
    expected = x & walking & ~np.r_[False,walking[:-1]] & (walking.cumsum()>1)
    np.testing.assert_array_equal(expected,d.switch.to_numpy()[1:])
    return expected,side


def compare(data):
    f = audit(data,restricted)
    events = pd.read_csv("docs/phase2-a88-events.csv")
    events["accepted"] = [(s,i) in set(zip(f["events"].seed,f["events"].window))
                          for s,i in zip(events.seed,events.window)]
    assert events.accepted.sum()==len(f["events"])
    f["requests"] = events[["seed","window","side","accepted"]]
    cols = ["seed","epoch","side"]
    prior = pd.read_csv("docs/phase2-a88-paired.csv")
    p = prior.merge(f["paired"],on=cols,suffixes=("_88","_90"),validate="one_to_one")
    assert len(p)==151
    np.testing.assert_allclose(p.before_88,p.before_90,atol=1e-10)
    p["vs88"] = (p.after_90>0).astype(int)-(p.after_88>0).astype(int)
    f["comparison"] = p
    r = p[p.epoch>0]
    gates = f["gates"].set_index("criterion").observed
    tests = [("upright",gates.upright,16),("speed",gates.speed,.95),("turn_gain",r.vs88.sum(),4),
             ("sustained_gain",r.sustained_90.sum()-r.sustained_88.sum(),5),("right",gates.right,60)]
    q = pd.DataFrame(tests,columns=["criterion","observed","required"])
    q["passed"] = q.observed>=q.required
    f["partial"] = q
    return f


if __name__=="__main__":
    data = load(90,["memory"])
    frames = compare(data)
    np.savez_compressed(BASE+"body.npz",**data)
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv",index=False)
    for name in ["gates","partial","historical"]:
        print(frames[name].to_string(index=False))
    print(frames["paired"].query("epoch>0").groupby(["side","change"]).size())
    print(len(frames["events"]),frames["histories"].speed.median())
    print(frames["histories"].query("not upright"))
