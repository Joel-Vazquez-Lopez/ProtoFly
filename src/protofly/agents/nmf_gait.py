"""ProtoFly's own gait for the NeuroMechFly body (flygym 2.1.1), no recorded step data.

Structure from published fly walking (to verify against sources before any write-up): tripod coordination
(LF, RM, LH in antiphase with RF, LM, RH), step frequency about 10 Hz, stance about 60% of the cycle.
Each actuated leg joint follows   neutral + a_j * cos(phase) + l_j * lift(phase),
where cos(phase) moves the leg back during stance and forward during swing, and lift(phase) is a half-sine bump
during swing only. Adhesion is on in stance. The amplitudes a_j, l_j (one set per leg pair, mirrored left/right)
are free parameters, found by optimisation in the physics simulator (experiment 42).
Fly construction follows flygym_demo.complex_terrain.common.make_locomotion_fly (Apache-2.0), written anew here.
"""
import numpy as np
from flygym import Simulation
from flygym.anatomy import AxisOrder, JointPreset, Skeleton, ActuatedDOFPreset, BodySegment
from flygym.compose import NeuroMechFly, KinematicPosePreset, FlatGroundWorld, ActuatorType
from flygym.utils.math import Rotation3D

LEGS = ['lf', 'lm', 'lh', 'rf', 'rm', 'rh']
TRIPOD_OFFSET = {'lf': 0.0, 'rm': 0.0, 'lh': 0.0, 'rf': np.pi, 'lm': np.pi, 'rh': np.pi}
JOINTS = ['coxa-yaw', 'coxa-pitch', 'coxa-roll', 'femur-pitch', 'femur-roll', 'tibia-pitch', 'tarsus-pitch']
N_PARAMS = 3 * len(JOINTS) * 2  # per leg pair: stride amplitude and lift amplitude for each joint


def _joint_key(dof_name):
    a, b, axis = dof_name.split('-')
    child = b.split('_')[1]
    child = {'trochanterfemur': 'femur', 'tarsus1': 'tarsus'}.get(child, child)
    if child == 'coxa':
        return b[:2], f'coxa-{axis}'
    return b[:2], f'{child}-{axis}'


def make_fly(name='nmf'):
    pose = KinematicPosePreset.NEUTRAL.get_pose_by_axis_order(AxisOrder.YAW_PITCH_ROLL)
    sk = Skeleton(axis_order=AxisOrder.YAW_PITCH_ROLL, joint_preset=JointPreset.LEGS_ONLY)
    fly = NeuroMechFly(name=name)
    joints = fly.add_joints(sk, neutral_pose=pose, stiffness=0.05, damping=0.06)
    for jd, j in joints.items():
        if jd.child.link.startswith('tarsus') and jd.child.link != 'tarsus1':
            j.stiffness[0] = 7.5; j.damping[0] = 1e-2
    dofs = sk.get_actuated_dofs_from_preset(ActuatedDOFPreset.LEGS_ACTIVE_ONLY)
    fly.add_actuators(dofs, ActuatorType.POSITION, neutral_input=pose, kp=45.0, forcerange=(-65.0, 65.0))
    fly.add_leg_adhesion(gain=40.0)
    return fly, pose


class Gait:
    def __init__(self, fly, pose, params, freq_hz=10.0, duty=0.6):
        self.order = fly.get_actuated_jointdofs_order('position')
        look = pose.joint_angles_lookup_rad
        self.neutral = np.array([look.get(d.name, 0.0) for d in self.order])
        p = np.asarray(params, float).reshape(3, len(JOINTS), 2)  # pair (f, m, h), joint, (stride, lift)
        self.stride = np.zeros(len(self.order)); self.lift = np.zeros(len(self.order)); self.leg = []
        for k, d in enumerate(self.order):
            leg, jk = _joint_key(d.name)
            pair, j = 'fmh'.index(leg[1]), JOINTS.index(jk)
            sign = -1.0 if (leg[0] == 'r' and jk.split('-')[1] in ('yaw', 'roll')) else 1.0  # mirror
            self.stride[k] = sign * p[pair, j, 0]; self.lift[k] = sign * p[pair, j, 1]; self.leg.append(leg)
        self.offset = np.array([TRIPOD_OFFSET[l] for l in self.leg])
        self.leg_offset = np.array([TRIPOD_OFFSET[l] for l in LEGS])
        self.freq, self.duty = freq_hz, duty
        self.tau = 0.0  # gait time for action_step: advances at drive x real time

    def _stance_frac(self, ph):
        """Map phase to (in_stance, progress 0..1 within stance or swing)."""
        ph = np.mod(ph, 2 * np.pi) / (2 * np.pi)
        st = ph < self.duty
        prog = np.where(st, ph / self.duty, (ph - self.duty) / (1 - self.duty))
        return st, prog

    def action(self, t, drive=1.0, turn=0.0):
        """drive 0..1 scales stride on both sides; turn in -1..1 shortens the strides of one side."""
        st, prog = self._stance_frac(2 * np.pi * self.freq * t + self.offset)
        x = np.where(st, 1 - 2 * prog, -1 + 2 * prog)  # +1 front -> -1 back during stance, back to front in swing
        lift = np.where(st, 0.0, np.sin(np.pi * prog))
        side = np.array([1.0 - max(0.0, turn) if l[0] == 'l' else 1.0 + min(0.0, turn) for l in self.leg])
        angles = self.neutral + drive * side * self.stride * x + (drive > 0) * self.lift * lift
        st_leg, _ = self._stance_frac(2 * np.pi * self.freq * t + self.leg_offset)
        return angles, (st_leg | (drive <= 0)).astype(float)

    def action_step(self, dt, drive=1.0, turn=0.0):
        """Closed-loop use (exp. 43c): drive sets step frequency (gait time advances at drive x dt), strides keep
        their trained size; drive 0 holds the current pose with all feet down."""
        self.tau += max(0.0, min(1.0, drive)) * dt
        if drive <= 0:
            a, adh = self.action(self.tau, drive=1.0, turn=turn)
            return a, np.ones_like(adh)
        return self.action(self.tau, drive=1.0, turn=turn)


def build_sim(name='nmf', camera=False):
    fly, pose = make_fly(name)
    if camera:
        fly.colorize(); fly._protofly_cam = fly.add_tracking_camera()
    world = FlatGroundWorld()
    world.add_fly(fly, [0, 0, 0.5], Rotation3D('quat', [1, 0, 0, 0]))
    sim = Simulation(world)
    return sim, fly, pose


def _yaw(sim, fly, th):
    w, x, y, z = sim.get_body_rotations(fly.name)[th]
    return float(np.arctan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z)))


def evaluate(params, seconds=1.0, freq_hz=10.0, duty=0.6, sim_fly_pose=None, turn=0.0):
    """Run the gait and return (forward displacement mm, lateral mm, final thorax height mm)."""
    sim, fly, pose = sim_fly_pose or build_sim()
    sim.reset(); gait = Gait(fly, pose, params, freq_hz, duty); sim.warmup()
    th = fly.get_bodysegs_order().index(BodySegment('c_thorax'))
    p0 = sim.get_body_positions(fly.name)[th].copy(); t0 = sim.time; yaw0 = _yaw(sim, fly, th)
    n = int(seconds / sim.timestep)
    for _ in range(n):
        a, adh = gait.action(sim.time - t0, turn=turn)
        sim.set_actuator_inputs(fly.name, ActuatorType.POSITION, a); sim.set_leg_adhesion_states(fly.name, adh)
        sim.step()
    p1 = sim.get_body_positions(fly.name)[th]
    w, x, y, z = sim.get_body_rotations(fly.name)[th]
    up = 1 - 2 * (x * x + y * y)  # z-component of the body's up axis (1 = upright)
    dyaw = (_yaw(sim, fly, th) - yaw0 + np.pi) % (2 * np.pi) - np.pi
    evaluate.last_dyaw = float(dyaw)
    return float(p1[0] - p0[0]), float(p1[1] - p0[1]), float(p1[2]), float(up)
