# A59 · Coordinate starts, stops and turns at stance transitions

## Plan before analysis or simulation

Replay all 16 A57 histories with A56 walking and A54 steering unchanged. Compare two hand-designed mechanical transitions against the archived A56 body. At 10 Hz with 60% stance, each 50 ms half-cycle begins with 10 ms of overlapping commanded stance. This is gait phase, not measured foot contact. The rules below use only present and past motor commands, internal gait phase and the existing actuator state. No cue labels, intervention times, future samples, forced walking or posture resets. Keep the 100 ms filter, sensory resets, trained gait, warmup and body unchanged.

* **Blend.** At each walking half-cycle interpolate from the previous applied turn to the current filtered turn over the 10 ms overlap using a cubic smoothstep. On the first step from rest blend from neutral joint targets over that interval. Stop on the existing half-cycle boundary, hold the last joint targets with all six adhesion commands on, and resume blending from the held steering state.
* **Ramp.** Use the same turn and initial joint blending. Ramp gait speed linearly from zero to one over 10 ms at each start and back to zero over 10 ms at each stop. Integrate with midpoint speeds so the start loses and stop adds exactly 5 ms of gait phase, leaving the body at the center of overlapping stance. Continue turn blending at walking window boundaries. Hold the applied turn during braking, command all six adhesions during stops and hold pose once stationary. No new swing initiated during braking.

Record 50 ms poses and filtered steering, plus 1 ms upright and largest actuator change per window. Require matching filter, finite traces, expected gait phase and independently checked transitions. Report the 657014 fall separately. No more than two low-priority workers. No retuning or controller changes outside the experiment.

## Pass criteria

Use the A57 physical definitions, including no lag correction. For a useful mechanical candidate require all 16 histories upright (minimum up ≥0.8 at 1 ms samples), ≥15/16 each physical pauses, final recovery and strong advance, ≥15/16 initial turns, ≥110/135 reversals, ≥80% in each direction, ≥36/48 correct last-three reversals, and median strong speed ≥90% of A56. Require every criterion. If both pass prefer more complete physical passes, then more correct reversals, then Blend. Also report the full A57 validation criteria separately, including ≥12/16 complete passes and the unchanged neural restart gate. This is a development panel, not independent validation. No promotion or follow-up experiment.

## Results

**Neither candidate passed.** Blend met 6 of 10 mechanical criteria and Ramp met 4. Against the separate historical A57 criteria Blend met 4 of 11 and Ramp met 2. Keep the existing defaults. This is a development comparison on the same recorded inputs.

![The earlier falls under both phase-aware rules relative to A56](phase2-a59-balance.png)

### The fall moved earlier

History 657014 still overturned. During the 1.600–1.650 s window the maximum commanded joint change per integration step fell from 0.677 rad in A58 to 0.00749 rad with either rule. The first negative upright sample occurred at 1.633 s with Blend and 1.634 s with Ramp, compared with 1.719 s originally. The two new falls therefore began before the 1.650 s stop command. Ramp first crossed below the 0.8 upright threshold at 1.569 s, before the 1.600 s steering reset. Blend crossed at 1.614 s. The changes affected earlier gait and posture too. Smoothing alone failed to stabilize this restart and a unique cause cannot be assigned from the traces.

Ramp also overturned in 657011 at 4.044 s. All three overturned bodies remained inverted at the end. Low motion after inversion satisfied the numerical pause criterion. Of the 13 nominal pauses per candidate, only 12 with Blend and 11 with Ramp were in upright histories. Commanded adhesion does not verify physical support.

### All matched histories

| Outcome | A56 reference | Blend | Ramp |
|---|---:|---:|---:|
| Initial turns correct | 15/16 | 15/16 | 15/16 |
| Reversals correct | 104/135 | 108/135 | 104/135 |
| Left reversals | 51/67 | 53/67 | 52/67 |
| Right reversals | 53/68 | 55/68 | 52/68 |
| First three per history | 40/48 | 42/48 | 41/48 |
| Last three per history | 32/48 | 37/48 | 36/48 |
| Upright | 15/16 | 15/16 | 14/16 |
| Physical pause by path alone | 12/16 | 13/16 | 13/16 |
| Strong progress | 15/16 | 15/16 | 15/16 |
| Final progress | 15/16 | 15/16 | 14/16 |
| Median strong speed (mm/s) | 10.24 | 10.25 | 10.16 |
| Full passes | 0/16 | 3/16 | 2/16 |

The A56 reference used 50 ms sampling. Both A59 candidates gave the same upright classifications at 1 ms and 50 ms. Blend gained 13 reversals and lost nine. Ramp gained and lost ten each. Both missed the initial turn in 657001 and the pause threshold in 657003, 657008 and 657009. Blend passed all physical checks in 657002, 657011 and 657016. Ramp passed in 657002 and 657016. Neural start and stop decisions were intentionally frozen, leaving the timely neural restart tally at 10/16 for both.

### Verification and limitations

A phase assertion stopped the first two Ramp attempts before scoring. A 10 ms linear speed ramp advances gait phase by 5 ms, so the corrected implementation initializes the first start 5 ms into the overlap to place subsequent braking inside stance. Both attempts were repeated. The unchanged Blend runs were retained. All 32 completed traces passed timing and phase checks. Five tests passed across A57–A59. The experiment used no measured contact or posture feedback to alter the commands. A useful next diagnostic would measure actual foot support and thorax motion before the brief restart. No follow-up was run.

With PYTHONPATH=src run experiments/06_autonomy/stance.py under .venv-body/bin/python once per seed 657001–657016. Existing result archives are skipped. Use .venv/bin/python for stance_report.py, stance_figure.py and pytest on stance_checks.py. In the archive each control matrix contains gait time, applied turn, maximum joint increment, requested walking, ramp start and ramp brake. The up vector is sampled at 1 ms. The pose matrix follows A57.

[All histories](phase2-a59-histories.csv) · [Paired turns](phase2-a59-epochs.csv) · [Both sets of criteria](phase2-a59-gates.csv) · [Body and control traces](phase2-a59-body.npz)
