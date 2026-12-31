# A66 · What lifts the feet at restart?

## Plan and pass criteria before analysis or simulation

Use all 16 A57 recordings (657001–657016) with A56 walking, A54 steering, A59 Blend and the A65 original horizontal correction. Reproduce the original for 12 s within 1e−7 for poses, millisecond up and foot gaps. No vertical correction. Log thorax position and orientation, distal tarsus body origins, commanded and measured leg joints, foot clearances, adhesion and load every millisecond around 657014's 1550 ms restart (1250–1650 ms). Compare to the 15 stable original histories at the same elapsed times. Include actual restarts separately. No assumption that stable histories are in the same gait phase.

Trace the left middle and right front feet from stop onset (1300 ms) through restart, scheduled swing onset (1560), prior decision (1580) and last upright sample (1613). Split signed clearance change exactly into thorax height, body rotation, leg motion relative to thorax and change in the offset from distal origin to lowest tarsal surface. Split the rotation × leg interaction equally using endpoint averages. Require reconstruction within 1e−7. Report largest joint excursions and timing of first gap >0.10 mm, vertical up <0.95 and height rise >0.10 mm relative to restart. Call a shared dominant contributor only if the same positive term explains ≥50% of each net rise from 1550 to 1580. This accounting is kinematic. It does not identify which force caused rotation.

## Two earlier adjustments

Compare original with two symmetric, hand-set interventions after each stopped-to-walking transition following prior walking. Leave first start unchanged. Half-lift scales only the swing lift component to 50% during the first 50 walking ms after restart, keeping stride and steering. Re-entry blends the resumed joint targets, including horizontal correction, from the frozen pose over the first 30 ms with smoothstep. Thereafter use normal targets. Keep phase, commanded adhesion, walking, turn filter and stops unchanged. No seed, odour timing, foot gap or future input to either rule. No external force. At most two low-priority workers.

Require separate reporting for each rule. For mechanical rescue require 657014 and 657001 upright throughout, both target feet at least 0.10 mm closer to ground than original at 1580 ms, and either leg confirming A64 support during 1551–1613 ms (three consecutive tarsal samples with upward reaction minus commanded adhesion ≥10% body weight). Report first loss and both legs' support timing. Require no fewer correct reversals than original for steering preservation.

For adoption require rescue, steering preservation and all ten A61 gates. Require 16/16 upright at 1 ms, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% each direction, ≥36/48 late turns and ≥90% A56 median speed. Report A57 separately. Audit replay, phase, steering, restart timing, contacts and interventions. Reused development histories only. No retuning, default changes or follow-up. Stop after A66.

## Results

**Neither adjustment prevented a full-history fall or preserved steering.** Smoother re-entry got 657014 through the original failure window, then the fly overturned after a later restart. Half lift made the right front foot lower and the left middle foot higher in the critical swing. It also introduced a fall in 657001.

![Clearance at the restart and signed contributions to the original rise](phase2-a66-restart.png)

### How the feet rose

In original history 657014, both feet remained in contact throughout the pause from 1300 to 1550 ms. Thorax height increased from 1.293 to 1.318 mm over the pause. The fly restarted with vertical up 0.965 and both feet still touching. At 1560 ms the thorax had risen another 0.054 mm. Both feet still touched the ground. The first sampled adhesion commands off for the swinging legs occurred at 1561 ms, when vertical up first dropped below 0.95 and the left middle gap exceeded 0.10 mm. The right front gap crossed that mark at 1562 ms. Thorax rise exceeded 0.10 mm at 1563 ms. Both feet were over 0.56 mm clear by 1565 ms.

Signed contributions in mm from 1550 to 1580 ms are rounded independently.

| Leg | Thorax rise | Rotation | Leg motion relative to thorax | Surface offset | Net rise |
|---|---:|---:|---:|---:|---:|
| Left middle | +0.364 | +0.102 | +0.320 | +0.067 | +0.852 |
| Right front | +0.364 | −0.020 | +0.840 | +0.056 | +1.240 |

**No shared contributor met the 50% criterion.** The thorax rise accounted for about 43% of left middle clearance change. Leg motion accounted for 68% on the right front. Rotation contributed little to right front clearance at 1580 ms. Its contribution varied over time. By 1613 ms rotation added 0.603 mm on the left middle, almost as much as relative leg motion (0.610 mm).

The largest measured joint changes over the first 30 ms were left middle coxa roll (+0.452 rad) and right front coxa yaw (+0.504 rad). Peak commanded changes from the frozen pose were +0.549 and +0.469 rad respectively. These are angular excursions, not individual contributions to foot height. The decomposition uses the thorax's world vertical axis expressed in body coordinates and each distal origin relative to the thorax. Multiplying each endpoint change by the other quantity's endpoint mean splits their interaction symmetrically. The surface term includes changes in which part of the foot is lowest. These measurements cannot isolate the forces responsible for lifting the body.

At 1580 ms original thorax height reached 1.683 mm versus a stable median of 1.095 mm. Both stable median gaps were within 0.001 mm of ground. Those 15 histories are elapsed-time comparisons. For a separate restart-aligned reference, 170 original restart windows ended before first loss. At +30 ms their median left middle and right front gaps were 0.148 and 0.524 mm. The archive retains all 186 restarts per condition, including post-loss windows.

### Earlier intervention and rescue

| History 657014 | Original | Half lift | Re-entry |
|---|---:|---:|---:|
| Left middle gap at 1580 ms, mm | 0.852 | 1.003 | 0.646 |
| Right front gap at 1580 ms, mm | 1.240 | 0.876 | 1.186 |
| First up below 0.95 after restart, ms | 1561 | 1561 | 1568 |
| First up below 0.8, ms | 1614 | 1609 | 2611 |

Half lift reduced right front clearance by 0.364 mm but increased left middle clearance by 0.151 mm. Re-entry reduced the gaps by 0.206 and 0.054 mm, missing the 0.10 mm requirement on the right. Re-entry also reduced thorax rise at 1580 ms to 0.246 mm. It passed the original danger window but lost balance 111 ms after the 2500 ms restart. Half lift overturned 657001 after crossing the limit at 6064 ms, 64 ms after restart.

The planned support window includes the initial stance. Left middle already carried load at 1551 ms and last qualified at 1559 ms in original and half lift, 1560 ms in re-entry. This technically satisfies the support subcriterion in every arm. Neither leg re-established confirmed support after leaving the ground through 1613 ms. Right front never qualified in that window. Both interventions failed the combined rescue.

### Full physical panel

| Measure | Original | Half lift | Re-entry |
|---|---:|---:|---:|
| Upright | 15/16 | 14/16 | 15/16 |
| Upright pauses | 12/16 | 12/16 | 12/16 |
| Correct reversals | 112/135 | 108/135 | 107/135 |
| Left | 57/67 | 54/67 | 53/67 |
| Right | 55/68 | 54/68 | 54/68 |
| Late | 38/48 | 38/48 | 36/48 |
| Physical recoveries | 15/16 | 14/16 | 15/16 |
| Median speed, mm/s | 10.20 | 10.12 | 10.18 |
| Full physical passes | 4/16 | 4/16 | 3/16 |
| Mechanical gates passed | 8/10 | 5/10 | 5/10 |

Initial turns and strong advances reached 15/16 in all three arms. Both candidates missed balance, upright pauses, right turns and total reversals. Half lift also missed recovery and re-entry missed left turns. The historical A57 panel failed in all three conditions with 10/16 timely command sequences and fewer than 12 full passes each.

This is a repeated panel of frozen neural commands. Both interventions operate on every restart, so earlier changes can influence subsequent failures. A useful next test would isolate how support transfers between legs as adhesion releases at swing onset. No follow-up ran and no default changed.

### Verification and reproduction

Protocol b378d39 preceded analysis and simulation. All 48 replays completed. All original poses, up and clearance traces agreed with A65 within 1e−7. The signed decomposition reconstructed gap changes within 1e−7. Force cross-checks, contact geometry, control timing, phase, steering, adhesion and restart target checks passed. Seventeen checks across A59–A66 passed.

From the repo root set PYTHONPATH=src. With the existing weights and body environment run experiments/06_autonomy/restart_lift.py using .venv-body/bin/python once per seed 657001–657016. Completed files are skipped. Use .venv/bin/python for restart_lift_report.py and restart_lift_figure.py in the same folder. Audit the published data with

```sh
PYTHONPATH=src .venv/bin/python -m pytest -q experiments/06_autonomy/{restart_lift,reach,support,touchdown,swing,leg,reflex,stance}_checks.py
```

[Motion trace](phase2-a66-trace.csv) · [Event timing](phase2-a66-timing.csv) · [Joint excursions](phase2-a66-joints.csv) · [Restart windows](phase2-a66-restarts.csv) · [Histories](phase2-a66-histories.csv) · [Turns](phase2-a66-epochs.csv) · [All criteria](phase2-a66-gates.csv)

[Original](phase2-a66-original.npz) · [Half lift](phase2-a66-half.npz) · [Re-entry](phase2-a66-ease.npz). Archives retain A64 horizontal control and sensor fields plus clearance. Kinematic rows cover 1250–1650 ms and contain ms, thorax xyz, quaternion wxyz and six distal xyz origins in LF, LM, LH, RF, RM, RH order. Actual and commanded joint angles use the stored actuator order. Checkpoints contain ms and four 42-joint arrays for frozen pose, raw targets, half lift contribution and issued targets. Absent event times use −1.
