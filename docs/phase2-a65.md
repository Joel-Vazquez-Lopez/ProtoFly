# A65 · Can an airborne leg reach the ground in time?

## Plan and pass criteria before analysis or simulation

Replay 16 frozen A57 histories (657001–657016, 12 s each) with unchanged A56 walking, A54 steering and A64 original horizontal corrections. Require original poses and 1 ms vertical up to match A64 within 1e−7. Record minimum signed tarsal surface distance to the ground plane for each leg at 1 ms, including stops, and check agreement with contacts. Measure the left middle and right front clearance and support from 1570 ms to the original first loss in 657014. Compare at the same times with upright original histories.

Test three conditions from identical resets. Original has no vertical addition. Selective at 20 ms into each 40 ms swing requests a downward 0.15 mm shift from every airborne swinging leg only if thorax vertical up is positive and below 0.95. Broad does the same whenever vertical up is positive. Both use a distal tarsus world vertical Jacobian request with zero requested horizontal change, damping 0.2 and per-joint addition capped at 0.10 rad. Smooth in for 5 walking ms. Hold until A64 confirmed support or 50 walking ms after request, then fade from attained gain over 5 walking ms. Freeze pose and gains in pauses and latch support. Keep the A64 original horizontal rule separate. No clearance, future information or cue clock input to the controller, no new adhesion, external force, gait or neural changes. This is a hand-set engineering hypothesis on a reused panel.

Support requires three consecutive 1 ms tarsal contact samples with vertical ground reaction minus full commanded adhesion ≥10% of body weight. Compare each selective request to the same seed, leg and swing in original, requiring both airborne and upright to decision, and 40 elapsed ms observable. Treat first loss before confirmation as failure. Require ≥50 paired requests in ≥8 histories. Require median clearance reduction ≥0.02 mm at 10 ms after request on pairs still upright then, ≥80% selective support by 40 ms, and ≥10 percentage points more support than original. Report broad on its own matched pairs and on shared selective opportunities. Report losses, early contacts, leg differences and timeouts. For the index fall require either targeted leg to confirm support from 1580 ms before the original first loss and both 657014 and 657001 upright throughout for rescue.

Require all ten A61 physical gates. Require 16/16 upright at 1 ms, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% each direction, ≥36/48 late turns and ≥90% A56 median speed. Additionally require no fewer correct reversals than original for steering preservation. Report A57 separately. Claim selective success only with the reach, rescue, steering and physical tests all passing. Verify contact loads, geometry, timing, phase, steering, stops and vertical release. Use at most two low-priority workers. No retuning, default changes or follow-up. Stop after A65.

## Results

**Downward extension improved support on matched steps but did not preserve steering or prevent the fall.** Broad extension increased support within 40 ms from 4,763/6,954 (68.5%) to 5,537/6,954 (79.6%). The 11.1 percentage point gain exceeded the planned improvement threshold, while the support rate fell just below 80%. All 16 histories showed a positive paired rate difference. Correct reversals fell from 112 to 106 of 135.

Selective extension had only two eligible requests in one history, short of the required 50 pairs in eight histories. Both timed out without support. Three other selective requests occurred after first loss and are retained in the decision table. The two measured clearance reductions at 10 ms were 0.1468 and 0.1618 mm. This sample cannot establish selective effectiveness. Broad extension at the same two opportunities reduced clearance by a median 0.1340 mm relative to original and also produced zero confirmed supports by 40 ms.

![Clearance during the original fall and per-leg support rates](phase2-a65-reach.png)

### Why the original fly still overturned

At 1570 ms in 657014 the original left middle and right front feet were 0.620 and 1.082 mm above ground. At the 1580 ms decision those gaps had grown to **0.852 and 1.240 mm**. Both were far larger than the requested 0.15 mm extension. The corresponding medians across the 15 stable original histories were within 0.001 mm of the ground. This comparison aligns elapsed time only, so gait phases can differ.

By 1590 ms the selective gaps were 1.119 and 1.083 mm, compared with 1.265 and 1.245 mm in original. Neither leg made contact before the original loss at 1614 ms in any arm. Selective crossed the limit at 1614 ms too. Broad first touched with the right front foot at 1615 ms without confirmed support in the 40 ms window. Its left middle leg confirmed support at 1632 ms, after the deadline, and the fly crossed the limit at 1637 ms. The 23 ms delay was insufficient for rescue. All three kept 657001 upright. The replay shows a large clearance problem already present at the decision. It does not show that requesting a much larger extension would be safe or effective.

### Broad extension by leg

Median clearance fell 0.1029 mm at 10 ms versus matched original. There were 1,621 contacts within 10 ms versus 1,200 in original, and 256 timed-out extensions among the 6,954 pairs. A timeout uses 50 walking ms, while the support outcome uses 40 elapsed ms. Broad issued 7,578 requests in total, of which 7,544 met the pre-loss and recording-window criteria and 6,954 also had a comparable airborne original leg.

| Leg | Pairs | Original supported | Broad supported | Median clearance reduction, mm | Timeouts |
|---|---:|---:|---:|---:|---:|
| Left front | 1,249 | 57.7% | 57.0% | 0.0465 | 188 |
| Left middle | 1,354 | 63.1% | 72.1% | 0.1601 | 66 |
| Left hind | 1,229 | 41.7% | 76.6% | 0.1785 | 0 |
| Right front | 1,354 | 87.7% | 95.8% | 0.1382 | 2 |
| Right middle | 940 | 100% | 100% | 0.0001 | 0 |
| Right hind | 828 | 66.2% | 80.9% | 0.0760 | 0 |

The left hind contributed 429 of the 774 additional supported steps. The left front gained no support and accounted for most timeouts. Prior adjustments change the trajectory and which feet are airborne, so paired displacements include accumulated effects. Steps within one history are correlated. The broad results do not validate the selective rule.

### Physical performance

| Measure | Original | Selective | Broad |
|---|---:|---:|---:|
| Upright | 15/16 | 15/16 | 15/16 |
| Upright pauses | 12/16 | 12/16 | 12/16 |
| Correct initial turns | 15/16 | 15/16 | 14/16 |
| Correct reversals | 112/135 | 111/135 | 106/135 |
| Left | 57/67 | 56/67 | 58/67 |
| Right | 55/68 | 55/68 | 48/68 |
| Late | 38/48 | 38/48 | 36/48 |
| Median speed, mm/s | 10.20 | 10.20 | 10.24 |
| Full physical passes | 4/16 | 4/16 | 0/16 |
| Mechanical gates passed | 8/10 | 8/10 | 5/10 |

Every condition reached 15/16 for strong advances and recovery. Both interventions failed steering preservation. Broad lost seven right turns and gained one left turn. Selective missed balance and upright pauses. Broad also missed initial turns, right-turn accuracy and total reversals. The separate A57 panel failed for all arms, with 10/16 timely command sequences and fewer than 12 full passes each.

These are hand-set corrections on frozen command histories. The experiment does not demonstrate learned natural balance. The next question is when the two feet begin rising during the restart and whether an earlier change in lift could preserve steering. No follow-up ran and no default changed.

### Verification and reproduction

Protocol 288c974 preceded measurement and simulation. Two initial launches stopped before the first gait step because a gait update block was missing. Restoring it required no protocol change. All 48 replays then finished. All 16 original replays matched A64 within 1e−7. Ground forces were cross-checked against FlyGym every 500 ms. The signed minimum distance across five tarsal meshes per leg agreed with the 0.001 mm contact margin at 1 ms. Negative gaps indicate slight penetration in the simulation. The archive audit reconstructed vertical triggers, gains, support, release, horizontal control, pauses, phase and steering. Fifteen checks across A59–A65 passed.

From the repo root set PYTHONPATH=src. With the existing weights and body environment run experiments/06_autonomy/reach.py using .venv-body/bin/python once per seed 657001–657016. Completed files are skipped. Use .venv/bin/python for reach_report.py and reach_figure.py in the same folder. Audit the published data with

```sh
PYTHONPATH=src .venv/bin/python -m pytest -q experiments/06_autonomy/{reach,support,touchdown,swing,leg,reflex,stance}_checks.py
```

[Summary](phase2-a65-summary.csv) · [Fall trace](phase2-a65-fall.csv) · [Decisions](phase2-a65-decisions.csv) · [Pairs](phase2-a65-pairs.csv) · [Histories](phase2-a65-histories.csv) · [Turns](phase2-a65-epochs.csv) · [Criteria](phase2-a65-gates.csv)

[Original](phase2-a65-original.npz) · [Selective](phase2-a65-selective.npz) · [Broad](phase2-a65-broad.npz). Archives retain A64 fields and add clearance in mm, vertical gain and vertical requests in the A64 event format. Decisions record airborne opportunities. Touch, support and release times in the decision table are relative to the decision, with −1 for absent events. Leg order is LF, LM, LH, RF, RM, RH.
