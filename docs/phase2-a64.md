# A64 · Hold a foot correction until the leg supports weight

## Plan before analysis or simulation

Replay all 16 A57 histories (657001–657016, 12 s each) with unchanged walking, steering and Blend gait. Use A63 present lean, the better steering arm. At 10 ms into swing request the same bounded Jacobian adjustment for airborne legs with vertical up positive and horizontal lean ≥0.15. Compare three arms from identical resets.

* Original reproduces A63 present, cancelling on touch or fading by nominal stance. Require poses and 1 ms up within 1e−7.
* Timed holds until 50 walking ms after request, then fades over 5 walking ms.
* Load holds until confirmed support or a 75 walking-ms timeout, then fades over 5 walking ms.

All ramp in over 5 ms. If support occurs during ramp, fade from the attained value. Keep the offset through nominal stance when necessary. Freeze the entire pose and offset during stops, still sensing support and latching release for restart. No new decision on a loaded foot, changes to adhesion, gait frequency, neural commands or external forces. At most two low-priority workers. No retuning or defaults changed.

Record per-leg vertical ground reaction every ms and cross-check against FlyGym. To avoid mistaking adhesion for weight support, conservatively subtract the full commanded adhesive force (40 simulator units per active leg) from that leg's vertical reaction. Require tarsal contact and residual upward force ≥10% of model weight for three consecutive samples. This proxy can undercount support if adhesion is only partly engaged. Distinguish first touch, confirmed support and timeout.

## Pass criteria

Use requests before first vertical up below 0.8 with a full 75 elapsed-ms observation window. Count loss before confirmation as failure. For all three arms report support rate, time to support and whether the correction was still nonzero at confirmation, measured immediately before release. Require ≥80% of load requests supported within the window and ≥95% of those still corrected at confirmation. Require ≥50 matched pre-loss support pairs across ≥8 histories against original at identical seed, leg and request time. Project change in tarsal contact centroid relative to thorax in yaw-aligned coordinates at first confirmation onto load request direction. Require median ≥0.01 mm and >50% positive. Report late support (confirmation ≥30 elapsed ms after request) separately. Compare against timed release to isolate whether sensing load helps.

Apply the ten A61 physical gates. Require 16/16 upright at 1 ms, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% each direction, ≥36/48 late turns and ≥90% A56 median speed. Report A57 separately. Require 657001 and 657014 upright for paired rescue. Claim a load-specific advantage only if load passes support, placement and all ten gates with more upright histories and no fewer reversals than both controls. Audit sensor timing, offset limits, phase, steering, stops and release. This is a reused development panel with hand-designed feedback. Report failures and stop after A64.

## Results

**Holding the correction worked. Balance did not improve, and steering worsened.** The load controller passed the support and placement criteria, but failed the paired rescue and the combined control test. All three arms overturned in 657014 and stayed upright in the other 15 histories, including 657001.

### Support and placement

| Eligible requests | Original | Timed | Load |
|---|---:|---:|---:|
| Requests before first loss with full window | 1,901 | 1,919 | 1,798 |
| Any touch within 75 ms | 1,850 | 1,870 | 1,748 |
| Support before loss within 75 ms | 1,808 (95.1%) | 1,817 (94.7%) | 1,710 (95.1%) |
| Median time to confirmation | 45 ms | 47 ms | 47 ms |
| Correction still active at confirmation | 0% | 83.7% | 100% |
| Confirmations at ≥30 ms | 1,354 | 1,438 | 1,359 |
| Still active among those late confirmations | 0% | 79.4% | 100% |

The original rule cancels on first contact. The load rule waits for three consecutive qualifying samples, so retention measures whether the implementation held the correction as intended. It does not show a higher probability of support. Of 1,798 load requests, 50 had no touch within 75 ms and 38 touched without qualifying in time before loss. Seven hit the walking-time limit. The performance window uses elapsed time, so pauses can delay release beyond the scoring window.

![Cumulative support and displacement at confirmation](phase2-a64-support.png)

Across 1,140 matched load pairs in all 16 histories, the median shift toward the request was **0.0728 mm**, with 1,019 positive (89.4%). The 891 late pairs reached 0.0750 mm and 818 positive (91.8%). Timed release also moved the foot, with median 0.0566 mm and 922/1,161 positive (79.4%). Its 911 late pairs reached 0.0574 mm and 724 positive (79.5%).

Support is a conservative proxy. Simulated weight was 10.0485 force units. We required tarsal contact and at least 1.00485 units of upward force after deducting commanded adhesion. The full deduction can understate actual load. The placement measure compares each successful intervention with the original at its own confirmation time. Different histories of movement and different qualifying requests can influence the comparison. The timer controls for extending the correction, with no attempt to match its duration on every step.

### Physical performance

| Measure | Original | Timed | Load |
|---|---:|---:|---:|
| Upright | 15/16 | 15/16 | 15/16 |
| Upright pauses | 12/16 | 12/16 | 12/16 |
| Reversals | 112/135 | 107/135 | 102/135 |
| Left | 57/67 | 57/67 | 54/67 |
| Right | 55/68 | 50/68 | 48/68 |
| Late | 38/48 | 37/48 | 35/48 |
| Median speed, mm/s | 10.20 | 10.12 | 10.09 |
| Full physical passes | 4/16 | 3/16 | 1/16 |
| Mechanical criteria passed | 8/10 | 6/10 | 5/10 |

All arms achieved 15/16 each on initial direction, strong advance and recovery. Load reached 98.5% of A56 speed. It missed upright histories, upright pauses, right turns, total reversals and late reversals. The earlier A57 validation also failed for all arms, with 10/16 timely command sequences. One nominal pause per arm came from an overturned body.

### The original fall

At 1570 ms in 657014, the left middle and right front legs received corrections. Neither touched down within the next 75 ms in any arm. The original crossed below 0.8 at 1614 ms, timed at 1622 ms and load at 1613 ms. Both load corrections were at full gain at 1612 ms and timed out at 1645 ms. Releasing early cannot explain this particular failure under load control. A horizontal placement request can persist while the foot remains airborne.

A useful next test would measure foot clearance and vertical reach at restart, including whether the feet descend far enough to take load without disrupting turning. No follow-up ran. These are engineered feedback rules on frozen neural commands. They do not establish naturally learned balance. No default changed.

### Verification and reproduction

Protocol 358d5b3 preceded simulation. All 48 replays finished. The 16 original replays matched A63 within 1e−7. Vertical reactions were checked against FlyGym every 500 ms. The archive audit reconstructed all eligible requests, the full gain time series, support timing and the timed and load release decisions. Phase, steering, elapsed time, adhesion and stop checks passed. Thirteen tests across A59–A64 passed.

With the existing weights and body environment set PYTHONPATH=src from the repository root. Run experiments/06_autonomy/support.py using .venv-body/bin/python once per seed 657001–657016. Completed files are skipped. Use .venv/bin/python for support_report.py and support_figure.py in the same folder. Audit the published data with

```sh
PYTHONPATH=src .venv/bin/python -m pytest -q experiments/06_autonomy/{support,touchdown,swing,leg,reflex,stance}_checks.py
```

[Leg summary](phase2-a64-support.csv) · [Requests](phase2-a64-requests.csv) · [Matched pairs](phase2-a64-pairs.csv) · [Histories](phase2-a64-histories.csv) · [Turns](phase2-a64-epochs.csv) · [Criteria](phase2-a64-gates.csv)

[Original](phase2-a64-original.npz) · [Timed](phase2-a64-timed.npz) · [Load](phase2-a64-load.npz). Archives retain A59 poses, up and controls. Sensor, lean and gain include time zero. Sensor columns are contact count, tarsal count, vertical reaction, adhesion command, and relative tarsal centroid xy (zero when absent). Events contain request ms, gait ms, leg index, release ms and gait ms, gain at release and seven joint offsets. Leg order is LF, LM, LH, RF, RM, RH. In the requests table touch, support and release times are elapsed offsets from request. −1 indicates unavailable or inapplicable. Original has no separate release trigger recorded.
