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
