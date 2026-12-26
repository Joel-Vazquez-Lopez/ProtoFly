# Embodiment: the ProtoFly brain in the NeuroMechFly body

Started 25 Dec 2026, approved by Joel (steps 1-5). Body: NeuroMechFly through `flygym` 2.1.1 (PyPI), installed in
`.venv-body` (611 MB on disk); bundled simplified meshes only, nothing else downloaded. flygym 2.x ships no walking
controller (its controllers live in the repository's `flygym_demo`, not downloaded), so ProtoFly has its own.

## Gait (protofly.agents.nmf_gait, experiment 42)

Fixed structure, from published fly walking (values to be checked against sources before any write-up): tripod
coordination, 10 Hz steps, stance 60% of the cycle, adhesion on in stance. Each leg joint follows
neutral + stride x cos-like stance/swing sweep + lift x half-sine in swing. The 42 amplitudes (3 leg pairs x
7 joints x stride/lift, mirrored left/right) are trained in physics with a simple evolution strategy, score =
forward distance in 1 s with penalties for drift, sinking, tilting and large amplitudes. No recorded kinematics
are used; training on recorded fly kinematics would need a dataset download (not done).
Brain-to-gait interface: `drive` (0-1) scales both sides' strides, `turn` (-1..1) shortens one side's strides.

## Brain-body loop (experiment 43)

Every 50 ms: odour at each antenna -> left/right Orco ORN rates -> 50 ms of the whole-brain model (substrate A, BPN
50 Hz) -> DNg100 and DNa02 spike counts -> drive and turn -> 50 ms of physics. The readout is hand-set, as in
experiments 26-34, and is not derived from the connectome. Conditions: walk (no odour), odour (intact brain), lesion
(odour, DNge054 -> DNg100 removed; diagnostic). Expected from Phase 0: walk walks, odour stops, lesion walks.

## Results so far (25 Dec 2026)

**Exp. 42 (gait, straight only):** 40 generations; best 18.8 mm forward in 1 s, upright (up 0.97), within the
speed range of walking flies. Gait alone: 37.7 mm in 2 s, but drifts 25 deg right at turn 0 and does not turn right
(turn -0.5: +2 deg in 2 s; turn +0.5: +34 deg). Video: results/exp42_gait.mp4.

**Exp. 43 (brain + body, exp. 42 gait, 3 s):**

| condition | path (mm) | distance to source start -> end (mm) | mean DNg100 per 50 ms | mean drive |
|---|---:|---|---:|---:|
| walk (no odour) | 34.9 | 21.5 -> 25.1 | 9.5 | 0.92 |
| odour, intact brain | 0.7 | 21.5 -> 20.4 | 0.2 | 0.02 |
| odour, DNge054 -> DNg100 lesion | 25.6 | 21.5 -> 18.3 | 4.3 | 0.53 |

The Phase 0 result carries into the body: the intact brain stops in odour; the lesioned brain walks. No odour
taxis: without odour the brain's DNa02 output is strongly left-biased (327 vs 63 spikes in 3 s), the fly circles
left, and the antenna-to-antenna odour difference is tiny (mean |cL - cR| about 0.001-0.003 at a 10 mm length
scale). Trajectories: results/exp43_trajectories.png.

**Exp. 44 (brain only, lesioned, 5 seeds):** DNa02 L - R spikes (100-1000 ms): none +81.6, equal 60/60 Hz +4.4,
left 100/20 Hz +77.2, right 20/100 Hz -52.4. A lateral odour difference reaches DNa02 in the ipsiversive
direction, and bilateral odour cancels the no-odour left bias.

**Exp. 42b (gait with turning, running):** retrained so that it walks straight and turns both ways symmetrically.
**Exp. 43b (next):** lesioned brain + exp. 42b gait + Minnick-style input (fixed total rate, amplified left-right
difference, gain 50, hand-set).

**Exp. 42b result:** 30 generations from exp. 42's best: 19.0 mm forward in 1 s, heading change -0.02 rad
straight, +0.54 rad (turn +0.6) and 0.60 rad (turn -0.6). With speed set by shrinking strides (drive 0.5) it veers
+57 deg/s at turn 0, so drive now sets step rate (Gait.action_step). At full rate turning is graded and symmetric:
turn -0.6/-0.3/0/+0.3/+0.6 -> -34/-18/+1/+11/+43 deg in 1 s; at half rate it is not (-27/+7/-36/-7/+31).

**Exp. 43b (lesion, fixed-total odour input, drive by stride size):** both lesion runs ended farther from the
source (21.5 -> 42.5 and 37.1 mm); DNa02 L-R tracked the odour asymmetry in the left-source run (r = 0.58) but the
gait did not execute turns at reduced drive. Trajectories: results/exp43b_trajectories.png.

**Exp. 43c (on/off speed: full step rate if drive >= 0.25, else stop; turn clipped to +/-0.6; seed 43, 5 s):**

| condition | path (mm) | closest approach (mm) | final distance (mm) |
|---|---:|---:|---:|
| walk, no odour | 85.8 | 8.7 | 65.4 |
| odour, intact brain | 4.7 | 20.6 | 20.8 |
| lesion, source left (20, 8) | 42.0 | 4.2 | 15.1 |
| lesion, source right (20, -8) | 82.7 | 6.8 | 38.2 |

Without odour the brain turns left; with the source on the right the lesioned fly curves right around it. One seed
each; repeated with seeds 1-5 (exp. 43d) and a direct measure: the fraction of 50 ms windows in which the turn
command points toward the source.

**Exp. 43d (as 43c, seeds 1-5; lesioned brain; L = source (20, 8), R = source (20, -8), W = no odour):**
"toward" = fraction of walking 50 ms windows with a non-zero turn command whose sign points at the source
(for W, measured against the (20, 8) source it cannot smell).

| condition | toward (mean, sd) | closest approach mm | final distance mm | path mm |
|---|---|---|---|---|
| L | 0.66 (0.11), every run >= 0.60 | 6.0 (5.3) | 32.5 (23.2) | 61.6 |
| R | 0.71 (0.10), every run >= 0.60 | 6.0 (3.0) | 26.2 (14.2) | 63.3 |
| W | 0.43 (0.16), every run <= 0.55 | 7.3 (1.0) | 68.7 (2.7) | 87.6 |

Odour vs no odour, Mann-Whitney U, two-sided (10 vs 5; scipy, ties present): toward U = 50, p = 0.0026 (no overlap); final distance U = 2, p = 0.0027. With the
four DNge054 -> DNg100 connections removed, the whole-brain model steers the body towards an odour source on either
side, and ends nearer to it than without odour. It does not stay at the source: it passes within about 6 mm and
walks on (nothing in the loop slows or stops the fly at the source). Hand-set elements: the lesion, the
fixed-total odour input with gain 50, the DNg100 / DNa02 readout, on/off speed. Exploratory, n = 5 per condition.

## Experiment 45 (brain only): sugar stops the walking command and drives feeding

BPN 50 Hz, 1 s, 5 seeds, 20 of Shiu et al.'s 21 sugar GRNs at 100 Hz, odour = all Orco ORNs at 60 Hz. Rule written
before running: walking stops if DNg100 falls >= 50%; feeding starts if MN9 (L+R) >= 20 spikes/s.

| condition | lesioned brain: DNg100 / MN9 | intact brain: DNg100 / MN9 |
|---|---|---|
| BPN | 177.8 / 42.2 | 173.8 / 41.2 |
| BPN + sugar | 25.8 / 194.4 | 25.8 / 194.4 |
| BPN + odour | 91.0 / 11.8 | 0.0 / 14.6 |
| BPN + odour + sugar | 0.0 / 65.8 | 0.0 / 61.2 |

Sugar meets both criteria in both brains (DNg100 -85% without odour, -100% with odour). Note: BPN alone already
drives MN9 at about 42 spikes/s; sugar raises it 4.6-fold.

## Experiment 46 (written before running): odour source with a food patch

As exp. 43d (lesioned brain, gate control, fixed-total odour input), plus a food patch of radius 3 mm at the source;
sugar GRNs at 100 Hz while the thorax is on it. 8 s, seeds 1-5, source left (20, 8) and right (20, -8).
Readouts per run: reached the patch (yes/no), time on the patch, whether the fly stops on it (drive < 0.25 in >= 80%
of windows on the patch), MN9 on vs off the patch.

## Experiment 46 result (25 Dec 2026)

| run | reached patch (t) | stopped on patch | MN9 per 50 ms on / off | final distance (mm) |
|---|---|---|---|---:|
| L s1, s2 | no | - | - / 0.7-0.8 | 16.6, 17.4 |
| L s3, s4, s5 | yes (1.10, 1.25, 1.15 s) | 99% of windows; stayed 98-100% | 2.4-3.9 / 0.6-0.8 | 3.9, 1.4, 1.4 |
| R s1, s2 | no | - | - / 0.8 | 16.6, 12.8 |
| R s3, s4, s5 | yes (1.25, 1.40, 1.55 s) | 98-99%; stayed 100% | 2.9-3.3 / 0.8-0.9 | 2.8, 0.8, 2.3 |

6 of 10 flies reach the patch; every one that reaches it stops, stays and drives MN9 3-5 times above its off-patch
level, with no rule for stopping other than the brain's own response to sugar. In three of the four misses (L s1,
R s1, R s2) the body slips about 4 mm sideways at about 0.6 s and sinks to z = 0.45-0.55 mm (normal about 1.0-1.3),
after which it no longer moves although the brain still commands walking: a body failure, most likely from the gait
switching on and off between 50 ms windows mid-stride. **Exp. 46b (written before running):** same runs with the
gate_smooth control (hysteresis, 100 ms turn filter) and body tilt recorded; same readouts.

**Exp. 42c result:** stronger turning, 30 generations from 42b's best: 20.3 mm forward in 1 s, straight heading
change -0.34 rad, turn +1 / -1 -> 2.10 / 2.09 rad in 1 s (about 120 deg/s each way), upright (up 0.97).
**Exp. 46c (written before running):** exp. 46b repeated with the exp. 42c gait and turn limit +-1.0; same readouts.

**Exp. 46c result** (exp. 42c gait, turn limit 1.0, 8 s, seeds 1-5): source left 4/5 reached the patch (3 within
1.1 s), all four stopped (91-99% of windows) and stayed (100%), MN9 0.5-0.8 -> 2.8-5.2 spikes per window; source right
0/5. No falls (min up 0.92). The right-source flies do turn right (mean turn -0.31 to -0.39, DNa02 L-R about -2) and
pass within 6-11 mm of the source in the first second, then orbit it at 15-19 mm: with DNa02 counts of about 2 per
window, the gain of 0.15 commands only a third of the available turn, too little to close in at 20 mm/s.
**Exp. 46d (written before running):** exp. 46c with turn gain 0.4 (E43_TURNGAIN); prediction: right-source flies
reach the patch in >= 3/5; left stays >= 4/5. Same readouts.

**Exp. 46d result** (turn gain 0.4, exp. 42c gait, 8 s, seeds 1-5): **prediction met.** Source left 5/5 reached the
patch (4 within 1.9 s), stopped (93-99% of windows) and stayed (100%). Source right 3/5 reached it (1.6-3.4 s); two
stopped and stayed (98%), one left the patch and came back (on food 34% of the time after first contact, back on it
at the end); the two misses came within 3.3 and 4.0 mm of the source (patch radius 3 mm) and ended 9-10 mm away.
MN9 rose 3-6x on food. No falls (min up 0.90). Overall 8/10 reach food, against 4/10 in exp. 46c.
Hand-set elements remain: the DNge054 -> DNg100 lesion, the readout (drive from DNg100, turn from DNa02 with gain
0.4) and the gait (trained in simulation, not fitted to fly kinematics).

## Replay of the two learning odours · 26 December 2026

[49o](49o-lateral.md) and [49p](49p-broad.md) compared narrow and broad stimulation under the four-edge diagnostic lesion, 50 Hz BPN drive and a hand-set ×5 KC weight scale. [49r](49r-mixture.md) and [49t](49t-stronger.md) then supplied a common component on 1,421 other sensory cells. This kept the odour-specific channels distinct while recruiting the broad steering response.

We replayed 108 fixed 900 ms motor sequences through the trained 42c gait using the 46d controller. Every replay stayed above the 0.8 upright cutoff at the sampled endpoints. Commands came from a brain without training-induced changes. Sensory drive did not depend on the simulated fly's position during these replays.

| Stimulus | DM1 left | DM1 right | DM4 left | DM4 right |
|---|---:|---:|---:|---:|
| [Narrow alone](49s-body.md) | 2/6 | 6/6 | 0/6 | 6/6 |
| [Common component 20/4 Hz](49s-body.md) | 6/6 | 5/6 | 2/6 | 6/6 |
| [Common component 50/10 Hz](49t-stronger.md) | 6/6 | 6/6 | 4/6 | 6/6 |
| [Same 50/10 Hz, fresh seeds](49w-repeat.md) | 6/6 | 6/6 | 6/6 | 6/6 |

Entries count final heading changes toward the source. The separate broad control passed 6/6 per side, completing the 108 trials. These results establish a way to test both odours in the same movement setup. Learned preference remains an open question.

## Reward-conditioned body replays · 26 December 2026

[49z](49z-body.md) and [49za](49za-transfer.md) added 144 fixed-input replays, split evenly between full and half intensity. The body received actual recorded motor commands under baseline, DM1 reward and DM4 reward. A separate [motor audit](49zb-motor.md) compared the same paired trials at the steering neurons, controller and body.

| Intensity | Baseline correct | DM1 reward | DM4 reward |
|---|---:|---:|---:|
| Full | 22/24 | 22/24 | 24/24 |
| Half | 17/24 | 18/24 | 16/24 |

Correct turn counts alone cannot show preference. Neither odour showed a reliable increase in turning toward the rewarded source at either intensity. All path and upright criteria passed.
