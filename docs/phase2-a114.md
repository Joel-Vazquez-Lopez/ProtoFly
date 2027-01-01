# A114 · Can front legs regulate lateral load without losing steering?

## Plan and pass criteria before runs

Use the 16 A113 development histories and all 135 original reversals. Score drift on the same 129 eligible turns in N (neutral) and H (previously steered), restoring identical states after the first 50 ms of walking with zero subsequent steering. Keep pauses. Separately test steering on all 135 complete turns from their original A81 starts with the actual odour-driven commands intact (S). Rewind each intervention independently. No cumulative or fresh-history claim. Maximum two low-priority workers.

Compare sham, yield and reverse. Each front leg independently senses signed lateral ground reaction in the heading frame over the last completed millisecond. If tarsal contact occurred, request 0.03 mm in the direction of that force at 0.30 body weights, linear and saturated, so the leg yields to load. Reverse uses the opposite sign. Otherwise request zero. Convert with the current tip Jacobian and A111 damped solve (0.04 rad per joint cap). Move 10% toward that offset over the next walking millisecond by linear interpolation. Freeze during pauses and relax toward zero on resuming until new contact data arrive. Start with zero offset. No steering signal, cue label, clock since reversal, desired heading or other replay enters the reflex. The force sensor and gains are hand-set simulation assumptions. Leave defaults unchanged.

Require exact restoration, finite records, identical gait times, walking flags and delivered steering within arms, sham poses, controls and 1 ms up matching A110 (N,H) and A81 (S) within 1e−7. Verify A110 contact, lateral force and moment for N,H sham, sampled force and root wrench checks as in A110, causal saturation and command bounds. Stop interpretation for validation failures.

* Load regulation requires ≥0.01 body weight median paired reduction in mean absolute front lateral reaction (average of two absolute 1 ms forces over the first 100 walking ms available) in **both** N and H. Require ≥0.01 body weight × mm median reduction in H minus N front lateral moment in that window, positive in ≥12/16 history medians, plus positive median reduction in full front moment. Report middle and hind compensation and subsequent yaw.
* Drift requires ≥0.05 rad median paired reduction of the full post-checkpoint H minus N yaw gap, positive medians on both cue sides and phases and in ≥12/16 histories, and a positive lower bound of a 97.5% percentile interval (10,000 whole-history resamples, seed 714000). Require H reduction ≥0.05 rad, lower median absolute H yaw and median absolute N yaw at most 0.02 rad above sham. Require positive median paired advantage over the opposite intervention for gap and lateral moment.
* Safety in each of N, H and S requires every 1 ms up ≥0.8, median paired minimum-up loss ≤0.01, ratios of median peak target step ≤1.25, median horizontal path and mean contact fraction ≥0.95 of sham. Also require median forward progress ≥95% of positive sham (project 50 ms displacement on initial heading of each step).
* Steering preservation requires correct whole-turn yaw sign on ≥75% of S turns per side, at most five percentage points below sham per side and median paired cue-aligned yaw loss ≤0.05 rad per side. Report both sides even if sham misses the floor. All criteria must pass in one arm for success. Report reverse separately. No tuning.

## Results

**Neither response passed A114.** Yielding to sideways pressure reduced the median absolute load slightly and kept the fly upright. The median drift improvement was 0.45° against a 2.86° target. The interval included zero. The opposite response increased load and had a small negative median drift result. Both arms passed the safety and steering tolerances. The default gait remains unchanged.

![Load feedback compared with sham on drift and odour turns](phase2-a114-comparison.png)

### Drift after steering stopped

The 129 matched turns came from 16 histories. Positive numbers indicate less rightward drift relative to sham. Intervals resample histories and do not establish generalization beyond this development panel.

| Measure | Yield | Reverse |
|---|---:|---:|
| Median H minus N gap reduction | +0.45° | −0.23° |
| 97.5% interval | −0.20° to +1.03° | −0.81° to +0.14° |
| Positive history medians | 10/16 | 4/16 |
| Left / right cue reduction, rad | +0.01313 / +0.00077 | −0.00687 / −0.00373 |
| Phase 0 / 1 reduction, rad | +0.00243 / +0.01226 | −0.00652 / −0.00373 |
| H yaw reduction, rad | +0.02100 | −0.02141 |
| N yaw reduction, rad | +0.00824 | −0.01827 |
| Later gap reduction, 110 turns, rad | +0.00655 | −0.00839 |

Yield beat reverse by a paired median 0.01174 rad on drift and 0.00401 body weight × mm on lateral moment. Median absolute H yaw fell from 0.21800 to 0.19466 rad and N from 0.05967 to 0.04905. Reverse raised them to 0.24338 and 0.06246. Yield missed the required H reduction, gap reduction, history count and lower interval bound.

### Where the effect weakened

| Paired reduction over first 100 walking ms or available prefix | Yield | Reverse |
|---|---:|---:|
| N absolute load, body weights | +0.00387 | −0.00379 |
| H absolute load, body weights | +0.00324 | −0.00351 |
| Excess front lateral moment, body weight × mm | +0.00114 | −0.00292 |
| Positive lateral moment histories | 10/16 | 3/16 |
| Excess full front moment | −0.00045 | −0.00136 |
| Excess middle moment | −0.00058 | +0.00245 |
| Excess hind moment | +0.00031 | −0.00097 |

The legs responded in both neutral and previously steered replays. Neither load reduction reached 0.01 body weights. The excess lateral moment reduction also missed its 0.01 threshold. In an exploratory breakdown of yield, the remaining front moment terms together moved the other way (median reduction −0.00127). The summed six-leg moment reduction was only +0.00006. These are medians after pairing, so the rows need not add. This does not isolate a cause of the compensation.

### Balance and odour steering

| Response | Left correct | Right correct | Lowest up across N, H, S | Minimum forward ratio |
|---|---:|---:|---:|---:|
| Sham | 55/67 | 60/68 | — | 1.000 |
| Yield | 55/67 | 58/68 | 0.838 | 0.991 |
| Reverse | 52/67 | 60/68 | 0.837 | 0.999 |

Yield lost two previously correct right turns. Reverse lost three left turns. Neither gained any. Median cue-aligned losses on left and right were −0.02761 and +0.00572 rad for yield, +0.03170 and −0.00291 for reverse. Both stayed within the predeclared tolerances. Across the six active groups, median path and support ratios stayed above 0.987 and 0.991 respectively. Peak target step ratios were at most 1.001 and median minimum-up losses stayed below 0.0005.

### Audit and next question

All 135 reversals were replayed. Six lacked a second walking window for measuring drift. Both responses issued commands on all 129 eligible turns in each of N and H, and on 133/135 S turns. The other two had no walking and stayed in the steering score. Of 125,455 nonzero yield requests, 28,650 reached the displacement cap. Every request matched reconstruction from past force and contact. The largest extra joint step was below 0.00056 rad. Maximum sampled force discrepancy was 7.11 × 10⁻¹⁵ and maximum relative wrench error was below 7.2 × 10⁻¹⁶. All replay checks and 49 distinct tests passed.

**Proposed A115.** Distinguish the net sideways push of the two front legs from opposing loads that cancel. Trace both through stance, alongside forward-force torque and body rotation. Test whether a response to the net push could selectively reduce unwanted yaw without damping commanded turns. The current result gives little reason to increase both independent gains indiscriminately.

## Measurement details

The fly uses a separate front-leg response on each side. Its input approximates a load sensor with the simulator's net front-leg ground reaction, expressed in the level heading frame. A tarsal contact on any of the ten physics ticks enables that millisecond's sample. A 0.30 body-weight reaction or greater saturates the request. The simulated leg uses the same [damped inverse kinematics as A111](../experiments/06_autonomy/front_placement.py) to convert the request into joint targets. These are commanded offsets, not measured displacements. The implementation uses model geometry and force information. It does not show that an animal senses these quantities exactly or learns the rule.

For N and H, score from the end of the first walking window to the end of each reversal. For S, score the entire reversal, including pauses and turns with little or no walking. The steering replay uses [A81's recorded sensory drive and hand-set decoder](phase2-a81.md). Interventions can change movement but cannot change the sensory recording. This tests immediate steering under load feedback. Sustained navigation in a changing plume is a separate question.

Positive yaw means right in radians. A positive drift reduction means the intervention shrank the difference between H and N relative to sham. The moment columns use the same paired difference, in body weight × mm. Middle and hind values are full moments. Later yaw starts after the first 100 walking ms and requires further walking. Contact support is the mean tarsal contact fraction across six legs and all measured ticks. Forward progress sums signed projections on the thorax heading at the beginning of each 50 ms window.

## Reproduction

From the repository root with the simulation environment active, use these commands to repeat the physics, rebuild the tables and redraw the figure.

```sh
export PYTHONPATH=src OPENBLAS_NUM_THREADS=1
for seed in $(seq 657001 657016); do
  python experiments/06_autonomy/load_reflex.py "$seed" || exit 1
done
python experiments/06_autonomy/load_reflex_report.py
python experiments/06_autonomy/load_reflex_figure.py
```

To verify the published results directly from the archives, run `PYTHONPATH=src python -m pytest -q experiments/06_autonomy/load_reflex_checks.py` in the analysis environment.

[Neutral](phase2-a114-N.npz) · [Previously steered](phase2-a114-H.npz) · [Odour steering](phase2-a114-S.npz) · [Validation](phase2-a114-validation.csv) · [Turns](phase2-a114-turns.csv) · [Paired reductions](phase2-a114-pairs.csv) · [Safety](phase2-a114-safety.csv) · [Steering](phase2-a114-steering.csv) · [Pass criteria](phase2-a114-gates.csv)

Archive keys contain seed, reversal start window, arm and field. Each trace row covers 1 ms. Columns are six contact fractions (left then right, front to hind), signed leftward forces for the two front legs, their combined lateral moment and full moments for front, middle and hind pairs. Request columns give left and right foot commands in mm. Steering waveforms are stored once per matched set after checking exact equality.
