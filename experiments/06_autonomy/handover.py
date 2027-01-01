"""A68. First-swing adhesion and applied steering transitions."""
import sys
import numpy as np
from pathlib import Path
from support import Gauge, body, LEGS, SEEDS, smooth, trace
from transfer import groups

MODES = ("grip", "turn")


def path(exp, seed, mode):
    return Path(f"results/phase2_a{exp}_{seed}_{mode}.npz")


def simulate(seed, mode, exp=68, commands=None, feedback=None, probe=None, observer=None):
    from flygym.anatomy import BodySegment
    from flygym.compose import ActuatorType
    from protofly.agents.nmf_gait import build_sim, Gait, _yaw
    d = trace(seed, "a56") if commands is None else commands
    sim, fly, pose = build_sim()
    th = fly.get_bodysegs_order().index(BodySegment("c_thorax"))
    gait = Gait(fly, pose, np.load("results/exp42c_best.npy"))
    sim.reset()
    sim.warmup()
    dt = sim.timestep
    assert np.isclose(dt, .0001) and gait.freq == 10 and gait.duty == .6
    foot = Gauge(sim, fly, gait)
    weight = -foot.model.body_mass.sum()*foot.model.opt.gravity[2]
    assert weight > 0
    if observer is not None:
        observer.setup(foot)
    start = sim.time
    turn = applied = 0.
    last = gait.neutral.copy()
    poses, up, control, events = [], [], [], []
    sensor = np.zeros((12001, 6, 6))
    gains = np.zeros((12001, 6))
    lean = np.zeros((12001, 2))
    ramps = []
    effective = []
    restarts = []
    prev = False
    active = {}
    feet = np.zeros(6)
    ms = walking = 0

    def position():
        return sim.get_body_positions(fly.name)[th]

    def rotation():
        return sim.get_body_rotations(fly.name)[th]

    def sample():
        poses.append([sim.time-start, turn, *position(), _yaw(sim, fly, th), up[-1]])

    def sense():
        w, x, y, z = rotation()
        yaw = _yaw(sim, fly, th)
        lean[ms] = body([2*(x*z+w*y), 2*(y*z-w*x)], yaw)
        row = sensor[ms]
        foot.read(ms, row, feet, yaw, position())
        return yaw, row[:, 0]>0

    w, x, y, z = rotation()
    up.append(1-2*(x*x+y*y))
    sample()
    def window(r, shift=False, blend=None, pulse=None, zero_turn=False):
        nonlocal ms, walking, turn, applied, prev, last, feet
        first_jump = 0.
        schedule = []
        if r.clear_turn:
            turn = 0.
        origin = applied
        first = gait.tau == 0
        restart = bool(r.walking and not prev and not first)
        guard = (mode in ("guard","memory","veto") or feedback is not None) and abs(turn-origin)>.4 and abs(turn)>.6
        duration = 500 if restart and (mode=="turn" or guard) else 100
        out, stay = groups(walking)
        if restart:
            restarts.append([ms, walking, origin, turn, duration])
        if feedback is not None:
            decision = feedback(mode,r,turn,poses,control)
        jump = 0.
        for j in range(500):
            if j%10 == 0:
                yaw, ground = sense()
                for leg, e in list(active.items()):
                    age = walking-e[1]
                    if ground[leg] or age>=30:
                        del active[leg]
                if r.walking and walking%50==20 and up[-1]>0:
                    mag = np.linalg.norm(lean[ms])
                    if mag>=.15:
                        direction = np.array(body(lean[ms]/mag, -yaw))
                        for leg in ([1, 3, 5] if (walking%100==20) != shift else [0, 2, 4]):
                            if ground[leg]:
                                continue
                            assert leg not in active
                            offset = foot.correction(leg, direction)
                            e = [ms, walking, leg, -1, -1, 0., *offset]
                            active[leg] = e
                            events.append(e)
                if r.walking:
                    schedule = []
                    for leg, e in active.items():
                        schedule.append((leg, foot.indices[leg], np.array(e[6:]), walking-e[1]))
                else:
                    gains[ms+1] = gains[ms]
            turn += (r.target-turn)*dt/.1
            if r.walking:
                u = smooth(min(1., (j+1)/duration))
                applied = origin+(turn-origin)*u if j<duration else turn
                sent = 0. if zero_turn else applied
                if feedback is not None:
                    sent = decision(j,applied)
                    effective.append([applied,sent])
                angles, feet = gait.action_step(dt, drive=1., turn=sent)
                if blend is not None:
                    native, _ = blend.action(gait.tau, drive=1., turn=sent)
                    angles = native + smooth((j+1)/500)*(angles-native)
                if first and j<100:
                    angles = gait.neutral+u*(angles-gait.neutral)
                if restart and mode=="grip" and 50<=j<150:
                    feet[out] = 1-smooth((j+1-50)/100)
                if restart:
                    ramps.append([turn, applied, *feet])
                for leg, ix, offset, age in schedule:
                    step = (j%10+1)/10
                    t = age+step
                    gain = smooth(min(1., t/5, (30-t)/5))
                    if exp==109 and probe.monitor:
                        gain = probe.balance(gain,offset)
                    angles[ix] += gain*offset
                    if j%10==9:
                        gains[ms+1, leg] = gain
                if pulse is not None:
                    angles = angles + pulse[j]
                if exp in (114,115) and probe.record:
                    angles = probe.adjust(angles,j)
                jump = max(jump, np.max(np.abs(angles-last)))
                if j==0:
                    first_jump = jump
            else:
                angles, feet = last, np.ones(6)
            if exp==109 and probe.monitor:
                angles = probe.target(j,angles,last,r.walking)
            last = angles
            sim.set_actuator_inputs(fly.name, ActuatorType.POSITION, angles)
            sim.set_leg_adhesion_states(fly.name, feet)
            sim.step()
            if exp in (110,111,112,113,114,115) and probe.record:
                probe.read()
            if exp==108 and j<50:
                probe.force()
            if observer is not None:
                observer.read(ms*10+j%10)
            if j%10==9:
                _, x, y, _ = rotation()
                up.append(1-2*(x*x+y*y))
                ms += 1
                walking += int(r.walking)
        prev = r.walking
        sample()
        control.append([gait.tau, applied, jump, int(r.walking), 0, 0])
        return first_jump

    rows = list(d.iloc[1:].itertuples())
    if exp==106:
        shifted = mode=="opposite"
        if shifted:
            gait.offset += np.pi
            gait.leg_offset += np.pi
        probe.setup(gait)
        for r in rows:
            window(r,shift=shifted)
            probe.sample()
        probe.finish(poses,up,control,events)
        return
    if probe is not None:
        from copy import deepcopy
        mj = foot.mj
        backup = mj.MjData(foot.model)

        def state():
            kind = mj.mjtState.mjSTATE_INTEGRATION
            x = np.empty(mj.mj_stateSize(foot.model, kind))
            mj.mj_getState(foot.model, foot.data, x, kind)
            contacts = np.array([[c.geom1,c.geom2,c.dist,*c.pos,*c.frame] for c in foot.data.contact])
            return x, contacts, np.r_[ms, walking, turn, applied, prev, gait.tau, last, feet]

        def checkpoint(i,end,backup=backup):
            nonlocal ms, walking, turn, applied, prev, last, feet, active
            buffers = [poses, up, control, events, ramps, restarts]
            sizes = list(map(len,buffers))
            snapshot = deepcopy((ms, walking, turn, applied, prev, last, feet, active, gait.tau))
            initial = state()
            mj.mj_copyData(backup, foot.model, foot.data)
            offsets = gait.offset, gait.leg_offset

            def restore():
                nonlocal ms, walking, turn, applied, prev, last, feet, active
                gait.offset, gait.leg_offset = offsets
                mj.mj_copyData(foot.data, foot.model, backup)
                ms, walking, turn, applied, prev, last, feet, active, gait.tau = deepcopy(snapshot)
                for b,n in zip(buffers,sizes):
                    del b[n:]
                sensor[ms:ms+50*(end-i)] = 0
                gains[ms+1:ms+50*(end-i)+1] = 0
                restored = state()
                for a,b in zip(initial,restored):
                    np.testing.assert_array_equal(a,b)
                return restored

            return initial, offsets, restore

        if probe.exp in (98,104,105,107,108,109,110,111,112,113,114,115):
            probe.setup(foot,gait,weight)
            i = 0
            while i < max(probe.ends.values()):
                if i not in probe.ends:
                    window(rows[i])
                    i += 1
                    continue
                end = probe.ends[i]
                _,_,restore = checkpoint(i,end)
                probe.branch(i,end,rows,window,restore,poses,up,control,sensor)
                i = end
            probe.finish(poses,up,control)
            return

        if probe.exp in (93,95):
            thorax = int(sim._internal_bodyids_by_fly[fly.name][th])
            probe.setup(foot,thorax)
            for i in range(max(probe.ends.values())):
                if i in probe.ends:
                    end = probe.ends[i]
                    _,offsets,restore = checkpoint(i,end)
                    probe.branch(i,rows,offsets,gait,window,checkpoint,restore,poses,up,control)
                    restore()
                window(rows[i])
            probe.finish()
            return

        if probe.exp==91:
            thorax = int(sim._internal_bodyids_by_fly[fly.name][th])
            def velocity():
                v = np.empty(6)
                mj.mj_objectVelocity(foot.model, foot.data, mj.mjtObj.mjOBJ_BODY, thorax, v, 0)
                return v

            native_velocity = []
            for i in range(max(probe.ends.values())):
                if i in probe.ends:
                    end = probe.ends[i]
                    initial, offsets, restore = checkpoint(i,end)
                    probe.branch(i, rows, offsets, gait, window, velocity, restore,
                                 poses, up, control, sensor)
                    probe.initial[i] = restore()
                native_velocity.append(velocity())
                window(rows[i])
            probe.complete(poses, up, control, sensor, native_velocity)
            return

        def fork(i,end):
            initial, offsets, restore = checkpoint(i,end)
            gait.offset, gait.leg_offset = (x+np.pi for x in offsets)
            blend = deepcopy(gait) if probe.exp==86 else None
            if blend is not None:
                blend.offset, blend.leg_offset = offsets
            jumps = []
            for r in rows[i:end]:
                jumps.append(window(r,True,blend))
                if r.walking:
                    blend = None
            probe.record(i, "shift", initial, poses, up, control, sensor, jumps)
            restored = restore()
            jumps = [window(r) for r in rows[i:end]]
            probe.record(i, "native", restored, poses, up, control, sensor, jumps)

        i = 0
        while i < max(probe.ends.values()):
            if i in probe.ends:
                fork(i,probe.ends[i])
                i = probe.ends[i]
            else:
                window(rows[i])
                i += 1
        probe.finish(poses, up, control)
        return
    if exp in (88,90):
        from copy import deepcopy
        native = deepcopy(gait)
        offsets = gait.offset, gait.leg_offset
        shifted = False
        for r in rows:
            if r.switch:
                assert r.walking
                native.offset, native.leg_offset = gait.offset, gait.leg_offset
                shifted = not shifted
                gait.offset, gait.leg_offset = tuple(x+np.pi for x in offsets) if shifted else offsets
            window(r, shifted, native if r.switch else None)
    else:
        for r in rows:
            window(r)
    sense()
    if observer is not None:
        observer.finish(poses,control,up[1:])
        return
    if mode=="original" and exp==68:
        with np.load("docs/phase2-a66-original.npz") as f:
            for k, v in [("poses", poses), ("up", up[1:])]:
                np.testing.assert_allclose(v, f[f"{seed}_original_{k}"], atol=1e-7, rtol=0)
    np.savez_compressed(path(exp,seed,mode), poses=poses, up=up[1:], control=control, events=events,
                        lean=lean, sensor=sensor, weight=weight, gains=gains,
                        ramps=np.asarray(ramps).reshape(-1,500,8), restarts=restarts,
                        **({"effective":np.asarray(effective).reshape(-1,500,2)} if feedback is not None else {}))
    print(exp, seed, mode, "complete", flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in (["original"] if seed==657014 else [])+list(MODES):
        if not path(68,seed,mode).exists():
            simulate(seed, mode)
