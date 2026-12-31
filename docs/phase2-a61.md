# A61 · Foot placement, ground forces and leg-specific feedback

## Plan before analysis or simulation

Use the A57 histories with A56 walking, A54 steering and A59 Blend mechanics. First reproduce the first 4.1 seconds of all 16 Blend histories and the two Ramp histories that overturned (657011, 657014). Require pose and up agreement with A59 within 1e−7. For the 50 ms immediately before each of the three known first up <0.8 events, sample all leg-ground contacts at 1 ms. Use MuJoCo contact positions and signed world forces on the leg. Sum (contact position minus whole-fly centre of mass) cross force plus contact couple per leg. Cross-check force signs against FlyGym. These are ground-reaction moments about the fly centre of mass, not all internal joint torques or total body dynamics.

Compare with the median of 15 stable Blend histories at matched times. Measure fraction of samples with projected centre of mass outside the contact convex hull (fewer than three noncollinear points count as unsupported), average horizontal and vertical force, peak horizontal moment magnitude, and per-leg contributions. Flag placement if the unsupported fraction exceeds the median by ≥0.20, shear if mean net horizontal force exceeds twice the median, and torque if peak horizontal moment exceeds twice the median. Require ≥2/3 events for a recurring marker. Report the dominant leg by time-summed horizontal moment magnitude. These three events span two seeds.

## Intervention

Test a symmetric local load response in full 12 s Blend replays on all 16 histories. At each completed millisecond take the world horizontal axis z cross thorax up, which points along the rotation that increases current tilt. Project each leg's ground moment onto this axis normalized by max(axis length, 0.1). For each leg divide its positive projection by the sum of all six horizontal moment magnitudes (zero when unloaded). Set that leg's excursion target to 1 minus 0.60 times this fraction. Smooth each scale with 10 ms exponential decay during walking, starting at one. Hold pose and scale during stops. This is a hand-set engineering hypothesis using measured load and posture. No joint angle injection, external support, schedule input, changes to adhesion, gait frequency, filter or neural commands.

Pair each run with an offline uniform control applying the exact same time series of mean target scales to all six legs, so timing and average attenuation are matched. Compare also to the archived A59 Blend and A60 feedback results. At most two low-priority workers. Verify contact signs, torque calculations, causal scaling, matched average, time, poses, gait phase and steering. Retain all outcomes. No retuning or default changes.

## Pass criteria

Use all ten A59 mechanical thresholds without modification, with a stricter pause count requiring upright posture as well as low drift. Require 16/16 upright at 1 ms, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% in both directions, ≥36/48 late turns and ≥90% of A56 median speed. Report the A57 gates separately. Call a rescue only if 657014 remains upright throughout. Claim a leg-specific balance advantage only if the local rule passes all ten gates, has more upright histories than uniform and at least as many correct reversals. Development panel only. Stop after A61.

## Results

### What happened before the three earlier falls?

All 18 diagnostic replays matched A59 within 1e−7. Each cell below gives the event value followed by the median of 15 stable Blend replays over the same 50 ms. Forces and moments use simulator units. Shear is the mean magnitude of the net horizontal force. Vertical force is signed. Peak is the largest magnitude of the horizontal component of net ground moment.

| History and first crossing | Unsupported | Shear | Vertical | Peak | Largest cumulative leg moment |
|---|---:|---:|---:|---:|---|
| 657014 Blend, 1614 ms | 24% / 12% | 3.62 / 2.96 | 95.66 / 130.05 | 65.51 / 86.05 | Left hind |
| 657014 Ramp, 1569 ms | 0% / 16% | 1.80 / 3.02 | 190.98 / 126.68 | 65.57 / 84.34 | Right hind |
| 657011 Ramp, 4015 ms | 76% / 28% | 4.68 / 3.86 | 69.47 / 119.28 | 62.59 / 84.38 | Left middle |

**No recurring marker passed.** Only 657011 Ramp met the placement threshold. Its right front and right middle legs had no contacts during the window. Neither shear nor peak torque crossed the threshold in any event. All three peaks were below their matched medians. A large cumulative contribution can oppose other legs or arrest a tilt, so it does not identify a leg that caused a fall.

In 657014 Blend neither front leg touched down during the window. In the Ramp replay of the same history the projected centre of mass stayed inside the contact polygon for all 50 samples. This geometric test includes every active leg-ground contact point, including multiple points on one leg. It ignores load distribution, adhesion and momentum. Contact geometry alone cannot guarantee dynamic balance.

![Ground contact positions and net moments over the last 50 milliseconds](phase2-a61-contacts.png)

The lower traces show the median at each instant. The table uses the median of individual peaks. The stable group includes the Blend counterpart of 657011. Times are matched by elapsed simulation time, with no alignment by gait phase.

### Did choosing individual legs help?

**The rescue passed. The general balance test failed.** With local feedback 657014 stayed upright (minimum up 0.855) and turned correctly on 8/9 reversals. It still drifted 1.30 mm during the pause. The uniform control overturned after crossing the limit at 1626 ms. Conversely, local feedback overturned a previously stable fly in 657001 at 6079 ms while the uniform replay stayed upright. Both arms finished with one inversion each.

| Metric | A59 Blend | A60 feedback | A61 local | A61 uniform |
|---|---:|---:|---:|---:|
| Upright | 15/16 | 16/16 | 15/16 | 15/16 |
| Upright pauses | 12/16 | 12/16 | 12/16 | 12/16 |
| Correct reversals | 108/135 | 111/135 | 107/135 | 111/135 |
| Late reversals | 37/48 | 38/48 | 37/48 | 38/48 |
| Median speed, mm/s | 10.25 | 9.00 | 9.97 | 10.05 |
| Full physical passes | 3/16 | 1/16 | 2/16 | 3/16 |

Local passed 6/10 mechanical criteria. It missed upright histories, upright pauses, right turns (50/68) and total reversals. Left turns reached 57/67. Uniform passed 8/10, missing balance and upright pauses, with 54/67 left and 57/68 right. Both achieved 15/16 initial turns and physical recoveries. Strong advances reached 16/16 local and 15/16 uniform. Speeds reached 97.3% and 98.1% of A56. The median walking scale was 0.976 in both arms. Uniform is an offline comparison that depends on the paired local run.

The [separate A57 checks](phase2-a61-gates.csv) also failed. Both arms recorded 10/16 timely command sequences and 13 nominal pauses. One nominal pause in each was an overturned body. Full passes fell far short of 12/16. These are frozen command replays on a development panel, with no new neural histories or closed-loop odour navigation.

As a descriptive follow-up after observing 657001, the history table includes the 50 ms mean scales just before each new loss. The largest reductions in 657001 were left hind (11.5%) and right middle (7.0%). This association cannot establish causation. The rule acts throughout walking and changes subsequent loads. Scaling an entire leg's excursion may also change how it supports the body. A future test could measure whether the fly is tipping farther or already recovering, and separately evaluate where a swinging leg lands while leaving loaded stance legs alone. No further experiment ran. No default changed.

### Verification and reproduction

All 50 simulations completed. The plan was committed in eb3aef7. FlyGym force checks ran at each diagnostic sample and every 500 ms in local mode. Archived contact positions, forces and couples reproduced the six leg moments. Recorded tilt and moment projections reproduced the targets. Mean smoothed scales matched within 1e−10 every millisecond. Time, phase, steering and stop checks passed. Seven tests across A59–A61 passed.

From the repo root with the existing body environment and gait weights, set PYTHONPATH=src. Run experiments/06_autonomy/leg_reflex.py with .venv-body/bin/python once per seed 657001–657016. Existing result files are skipped. Use .venv/bin/python for leg_report.py and leg_figure.py in the same directory. To audit the published archives directly, run:

```sh
PYTHONPATH=src .venv/bin/python -m pytest -q experiments/06_autonomy/{leg,reflex,stance}_checks.py
```

[Events](phase2-a61-falls.csv) · [Matched windows](phase2-a61-windows.csv) · [Individual legs](phase2-a61-legs.csv) · [Histories](phase2-a61-histories.csv) · [Turns](phase2-a61-epochs.csv) · [All criteria](phase2-a61-gates.csv)

[Blend](phase2-a61-blend.npz) and [Ramp](phase2-a61-ramp.npz) store points as ms, zero-based leg, world xyz position, force and couple. Samples contain ms, centre xyz, then force and moment xyz per leg. Leg order is LF, LM, LH, RF, RM, RH (left/right, front/middle/hind). The leg table averages relative positions over contact points, loads over all 50 samples and sums horizontal moment magnitudes. [Local](phase2-a61-local.npz) records the horizontal tilt axis and six moment pairs at the start of each ms. Both it and [uniform](phase2-a61-uniform.npz) retain targets, end-of-ms scales and up, plus A59 pose and control arrays.
