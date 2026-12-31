"""A93 checks using the public trajectory and checkpoint files."""
import numpy as np
from transfer_checks import tables
from momentum_report import audit, BASE


def test_archived_scores():
    with np.load(BASE+"forks.npz") as f:
        data = dict(f)
    frames = audit(data)
    tables(93,frames)
    d = frames["turns"]
    assert len(d)==336 and d.large.sum()==120
    assert len(d.drop_duplicates(["seed","epoch"]))==110
    for row in d.itertuples():
        k = f"{row.seed}_{row.request}_"
        from noisy import schedule
        start = schedule(row.seed)[row.epoch][0]
        own = k+f"{start}_{row.history}_"
        other = k+f"{start}_"+("return" if row.history=="native" else "native")+"_"
        v,w = data[own+"swap_velocity"]
        donor = data[other+"sham_velocity"][0]
        # Independent check using complex rotations and original world velocities.
        target = complex(*donor[3:5])*complex(*v[6:8])/complex(*donor[6:8])
        assert abs(target-complex(*w[3:5]))<1e-8
        delta = np.diff(data[own+"swap_qvel"],axis=0)[0]
        i = int(data[own+"swap_xy"])
        assert np.count_nonzero(np.delete(delta,[i,i+1]))==0
        assert abs(complex(*delta[i:i+2])-(target-complex(*v[3:5])))<1e-8
        for arm,value in [("sham",row.sham),("swap",row.swap)]:
            p = data[own+arm+"_poses"]
            angles = np.diff(p[:,5])
            assert abs(np.arctan2(np.sin(angles),np.cos(angles)).sum()*row.side-value)<1e-9
        assert row.closed==(row.stable and abs(row.swap-row.donor)<=abs(row.sham-row.donor)/2)


def test_walking_context():
    from velocity_context import analyze
    f = analyze()
    tables(94,f)
    assert f["timing"].interventions.sum()==336
    assert f["summary"].pairs.sum()==168
    with np.load("docs/phase2-a81-memory.npz") as f81:
        from noisy import schedule
        for r in f["pairs"].itertuples():
            i = schedule(r.seed)[r.epoch][0]
            assert bool(f81[f"{r.seed}_memory_control"][i,3])==r.walking
