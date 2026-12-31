# A98 · Do matched front-leg adjustments change steering?

## Plan before simulation

A96 identified right-front posture as a lead. A97 did not establish specificity. Use all 135 strong reversals in all 16 A57 recordings under the unchanged A81 walking and motor-memory rule. Each turn starts from the original trajectory. From identical checkpoints run a zero adjustment and four perturbations, left or right front, each in both directions. No cumulative changes. Retain even turns without walking as zero-exposure controls.

During the first walking window in the reversal, add a 50 ms sin² pulse to that leg's seven actuator targets along the existing mirrored stride vector. Normalize to 0.02 rad peak Euclidean norm per leg. Use both signs equally, no side or error information in the waveform. The diagnostic uses scoring boundaries to place the pulse. No gait reset, state teleportation, grip change or suppression of normal feedback. Verify equal mirrored magnitudes and signs, same integration state, contacts, prior commands and walking and steering inputs. Require sham poses, controls and 1 ms up to match A81 within 1e−7. Stop interpretation on mismatch.

Measure signed yaw toward the cue over the full reversal, first 50 ms of walking, minimum up, sign gains and losses and all six legs' tarsal contacts and vertical ground forces at 1 ms. During the pulse report manipulated-leg change versus sham in mean absolute vertical reaction difference in body weights and number of milliseconds with changed tarsal contact presence. Report first-sample contact status and split response by that status. Raw contact reactions include effects of adhesion. Do not equate them to net support.

## Pass criteria

Use exposed turns for sensitivity. Per turn and leg average the two absolute endpoint yaw changes versus sham. A right-front specificity signal requires the right median ≥1.5 times the left, median paired right-minus-left ≥0.005 rad, positive median paired differences in ≥12/16 recordings and on both cue sides, and no new balance losses (up below 0.8). Report the 95% percentile interval for the median paired difference from 10,000 resamples of whole histories with replacement, seed 698000. Report separately whether either leg gives stable ≥0.05 rad changes under at least one sign on ≥20% of exposed turns across ≥8 recordings without any new balance losses for that leg.

For each fixed leg and sign require ≥3 net correct reversals versus A81 across all 135, neither direction worse and no new instability for a steering benefit. Never choose a different sign per turn. Record all individual gains and losses. This is a local perturbation test on development histories, not a deployable policy or an independent validation. No default changes. Two low-priority workers maximum.

## Implementation

Each recording advances on the A81 control trajectory between checkpoints. At each reversal, the complete MuJoCo data and controller state are saved. The simulator rewinds to the checkpoint for each active pulse and again for the unchanged control. Only that control continues into the next reversal. Starting positions, velocities, contacts, prior commands and gait time therefore match within each comparison. The four interventions are repeated measurements on a common turn.

The seven angles cover three coxa, two femur, one tibia and one tarsus coordinate. The right-front stride vector mirrors the left with yaw and roll signs reversed. The positive pulse follows each leg's existing stride vector and the negative pulse opposes it. A positive pulse is not a request for a left or right turn. The target offset rises to a 0.02 rad vector norm at 25 ms and returns to zero at 50 ms. The same normal joint feedback, adhesion timing and gait continue. The actual leg motion depends on the dynamics. The offset is not a direct change to simulated posture.

A correct turn means a positive net yaw toward the cue. A gain requires the new turn to be correct and stable. A loss includes either an incorrect sign or a balance failure on a previously correct turn. The 1 ms vertical reaction measure is the absolute change from the original contact reaction, averaged over the 50 ms pulse and divided by body weight. Contact presence refers to the tarsus. Vertical reactions include all ground contacts on the leg. The first sample is taken before the first perturbed physics tick.

## Results

**The right front leg did not have a reliably larger steering effect. No pulse corrected a missed turn.** All tested trajectories stayed upright, with minimum up 0.854 across perturbation arms. The sham reproduced A81 through the last strong turn in every history. Of 135 reversals, 133 had walking and therefore received pulses. The two without walking (657003 reversal 3 and 657012 reversal 6) produced identical trajectories under all conditions. The 532 active pulses and eight unexposed comparisons share the same 135 original turns.

| Fixed pulse | Left correct | Right correct | Correct of 135 | Gains / losses |
|---|---:|---:|---:|---:|
| Unchanged control | 55/67 | 60/68 | 115 | — |
| Left front, positive | 55/67 | 60/68 | 115 | 0 / 0 |
| Left front, negative | 54/67 | 60/68 | 114 | 0 / 1 |
| Right front, positive | 55/67 | 59/68 | 114 | 0 / 1 |
| Right front, negative | 55/67 | 60/68 | 115 | 0 / 0 |

Both lost turns originally had small positive angles. The negative left pulse took 657007 reversal 7 from +0.02326 to −0.00118 rad. The positive right pulse took 657009 reversal 6 from +0.01954 to −0.00005 rad. Neither caused a fall.

### Sensitivity

After averaging both pulse signs within each exposed turn, the median absolute effect was 0.00690 rad for the left front and 0.00769 rad for the right front. The ratio was 1.11 against 1.5 required. Subtracting within each pair first gave a median right-minus-left difference of −0.00014 rad, with a 95% whole-recording bootstrap interval from −0.00154 to +0.00086 rad. The two summaries differ because the median of paired differences need not equal the difference of medians. Nine of 16 histories had a positive paired median. The paired median was −0.00165 rad for left cues and +0.00072 rad for right cues.

At least one pulse sign changed the angle by ≥0.05 rad on 7/133 left-leg tests across six histories and 12/133 right-leg tests across nine histories. Both fell short of the 20% threshold. The largest single changes were 0.133 and 0.173 rad respectively. These perturbations test one short movement along the normal stride direction. They cannot rule out other roles for the right front leg.

![Heading and ground reaction changes from matched front-leg pulses](phase2-a98-comparison.png)

### Contact and force

Each row counts individual pulses, including both signs. The reaction column is the median across pulses of the mean absolute vertical force change on the manipulated leg. Changed contact counts compare tarsal presence with the unchanged trajectory. A change at one or more sampled milliseconds counts once per pulse.

| Leg at onset | Pulses | Median reaction change, body weights | Pulses with changed contact | Total changed ms |
|---|---:|---:|---:|---:|
| Left grounded | 128 | 0.02308 | 120 | 415 |
| Left airborne | 138 | 0.00435 | 4 | 4 |
| Right grounded | 186 | 0.00490 | 53 | 152 |
| Right airborne | 80 | 0.00756 | 3 | 3 |

[A99](phase2-a99.md) compares both feet within each turn. The earlier [right-front posture association](phase2-a96.md) remains observational. No adjustment has been added to the default controller.

### Reproduction

[All turns](phase2-a98-turns.csv) · [Paired effects](phase2-a98-paired.csv) · [Six-leg forces and contacts](phase2-a98-contacts.csv) · [Contact summary](phase2-a98-grounded.csv) · [Histories](phase2-a98-histories.csv) · [Interval](phase2-a98-interval.csv) · [Criteria](phase2-a98-gates.csv) · [Archive](phase2-a98-forks.npz)

From the repository root with PYTHONPATH set to src, run [front_pulse.py](../experiments/06_autonomy/front_pulse.py) in the body environment for seeds 657001 through 657016. Run [front_pulse_report.py](../experiments/06_autonomy/front_pulse_report.py), [front_contact.py](../experiments/06_autonomy/front_contact.py) and [front_pulse_figure.py](../experiments/06_autonomy/front_pulse_figure.py) in the analysis environment. Use a separate working copy for regeneration. Verify the archived results without rerunning physics with the following command.

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -p no:cacheprovider experiments/06_autonomy/front_pulse_checks.py
```
