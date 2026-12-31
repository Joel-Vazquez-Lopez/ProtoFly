# A61 · Foot placement, ground forces and leg-specific feedback

## Plan before analysis or simulation

Use the A57 histories with A56 walking, A54 steering and A59 Blend mechanics. First reproduce the first 4.1 seconds of all 16 Blend histories and the two Ramp histories that overturned (657011, 657014). Require pose and up agreement with A59 within 1e−7. For the 50 ms immediately before each of the three known first up <0.8 events, sample all leg-ground contacts at 1 ms. Use MuJoCo contact positions and signed world forces on the leg. Sum (contact position minus whole-fly centre of mass) cross force plus contact couple per leg. Cross-check force signs against FlyGym. These are ground-reaction moments about the fly centre of mass, not all internal joint torques or total body dynamics.

Compare with the median of 15 stable Blend histories at matched times. Measure fraction of samples with projected centre of mass outside the contact convex hull (fewer than three noncollinear points count as unsupported), average horizontal and vertical force, peak horizontal moment magnitude, and per-leg contributions. Flag placement if the unsupported fraction exceeds the median by ≥0.20, shear if mean net horizontal force exceeds twice the median, and torque if peak horizontal moment exceeds twice the median. Require ≥2/3 events for a recurring marker. Report the dominant leg by time-summed horizontal moment magnitude. These three events span two seeds.

## Intervention

Test a symmetric local load response in full 12 s Blend replays on all 16 histories. At each completed millisecond take the world horizontal axis z cross thorax up, which points along the rotation that increases current tilt. Project each leg's ground moment onto this axis normalized by max(axis length, 0.1). For each leg divide its positive projection by the sum of all six horizontal moment magnitudes (zero when unloaded). Set that leg's excursion target to 1 minus 0.60 times this fraction. Smooth each scale with 10 ms exponential decay during walking, starting at one. Hold pose and scale during stops. This is a hand-set engineering hypothesis using measured load and posture. No joint angle injection, external support, schedule input, changes to adhesion, gait frequency, filter or neural commands.

Pair each run with an offline uniform control applying the exact same time series of mean target scales to all six legs, so timing and average attenuation are matched. Compare also to the archived A59 Blend and A60 feedback results. At most two low-priority workers. Verify contact signs, torque calculations, causal scaling, matched average, time, poses, gait phase and steering. Retain all outcomes. No retuning or default changes.

## Pass criteria

Use all ten A59 mechanical thresholds without modification, with a stricter pause count requiring upright posture as well as low drift. Require 16/16 upright at 1 ms, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% in both directions, ≥36/48 late turns and ≥90% of A56 median speed. Report the A57 gates separately. Call a rescue only if 657014 remains upright throughout. Claim a leg-specific balance advantage only if the local rule passes all ten gates, has more upright histories than uniform and at least as many correct reversals. Development panel only. Stop after A61.
