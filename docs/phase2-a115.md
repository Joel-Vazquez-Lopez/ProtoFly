# A115 · Can front legs share load information to reduce drift?

## Plan and pass criteria before simulation or analysis

Repeat [A114](phase2-a114.md) with its 16 development histories. Retain all 135 original turns. Restore the same neutral (N) and previously steered (H) starts, scoring the same 129 eligible turns after the first 50 ms of walking with zero subsequent steering. Keep pauses. Separately replay all 135 complete turns with the original odour-driven commands (S). No cumulative or independent validation claim. Two low-priority workers maximum. No changes to defaults.

Front feet may alternate contact. To let one leg respond to the other's recent load, keep the last 50 completed walking milliseconds (half a gait cycle at 10 Hz), clearing memory at pauses and branch starts. For each foot average its signed sideways reaction over bins with tarsal contact in that window. In the **shared** arm average those foot means equally over feet with samples. Opposite loads can cancel. In the **local** control each foot uses its own mean over the identical window. Both act only on feet grounded in the last completed ms. Use A114's unchanged gain, saturation, Jacobian, joint cap, interpolation and pause behaviour. Include unchanged sham and compare with archived instantaneous A114 yield. No cue, body yaw error, desired direction or advance knowledge of transitions enters either reflex. These sensors, memory and gains are hand-set assumptions.

Apply all A114 validation checks including exact restored states, gait and steering matches, forces and wrench checks. Verify sham traces against A114 within 1e−7. Reconstruct requests from the archived contact fractions and signed loads. Report coverage of bilateral memory and differences from local requests on identical samples. Require at least one changed request on ≥75% of eligible turns in each of N and H for coordination to have been delivered. Stop interpretation for validation failures.

* Measure net load as the mean absolute value of the **sum** of signed front lateral forces over the first 100 walking ms available. Report cancelling load (sum of absolute forces minus absolute sum) and the A114 per-foot measure separately. Require median paired net reduction ≥0.01 body weights in N and H, ≥0.01 body weight × mm median reduction in excess H minus N lateral moment, positive in ≥12/16 histories, and positive median reduction in excess full front moment. Report middle and hind changes and subsequent yaw.
* Score both arms against sham with A114's drift requirements. Require ≥0.05 rad median paired H minus N yaw gap reduction, positive within each side and starting phase and ≥12/16 history medians, positive lower 97.5% percentile bound (10,000 whole-history resamples, seed 715000), H reduction ≥0.05 rad, lower median absolute H yaw and median absolute N yaw no more than 0.02 rad above sham.
* Require all A114 safety and steering criteria. In each of N, H and S require all up ≥0.8, median paired minimum-up loss ≤0.01, ratios of median peak target step ≤1.25, path, support and forward progress ≥0.95 of sham. For each S side require ≥75% correct yaw signs, loss ≤5 percentage points and median paired cue-aligned yaw loss ≤0.05 rad.
* To credit coordination, shared must pass all above and beat local on paired median drift reduction (positive lower 97.5% history bound with the same draws) and lateral moment reduction (positive median). Report paired differences from A114 yield as context. No tuning.

## Results

**Sharing recent loads changed front-foot commands in all 129 eligible turns in both physical histories. It produced essentially zero median drift improvement.** Both controllers met the balance and steering tolerances. Neither met the force or drift criteria. The default gait stays unchanged.

![Drift reduction in each history and pooled, compared with sham and between controllers](phase2-a115-comparison.png)

| Paired comparison | Median drift reduction | 97.5% history interval |
|---|---:|---:|
| Shared versus sham | −0.003° | −0.386° to +0.616° |
| Local versus sham | +0.376° | −0.242° to +0.879° |
| Shared versus local | −0.095° | −0.496° to +0.055° |

The target against sham was +2.865°. Every interval included zero. The head-to-head estimate pairs controllers within each turn before taking the median, so it can differ from subtracting the first two rows.

### Did the other foot influence the response?

On shared trajectories, both feet had measurements in memory on 38,118 of 39,131 neutral request opportunities and 36,011 of 37,021 previously steered opportunities. Sharing changed 35,900 and 32,694 requests respectively compared with using local memory on those same samples. In S, sharing changed 43,650 of 48,840 opportunities across 133/135 turns. The other two turns had no walking. The reflex had ample opportunity to act.

### Drift and torque

| Median paired reduction versus sham | Shared | Local |
|---|---:|---:|
| Left / right cue drift, rad | −0.00179 / +0.00427 | +0.01201 / +0.00273 |
| Phase 0 / 1 drift, rad | −0.00303 / +0.00427 | +0.00198 / +0.01178 |
| Positive drift histories | 7/16 | 10/16 |
| H / N yaw, rad | +0.01079 / +0.00879 | +0.01956 / +0.01267 |
| Later drift, 110 turns, rad | +0.00254 | +0.00685 |
| N / H net load, body weights | +0.00215 / +0.00218 | +0.00202 / +0.00121 |
| N / H cancelling load | +0.00023 / 0.00000 | +0.00036 / +0.00045 |
| N / H mean per-foot load | +0.00117 / +0.00119 | +0.00129 / +0.00093 |
| Excess lateral front moment, body weight × mm | −0.00021 | −0.00053 |
| Positive lateral moment histories | 7/16 | 4/16 |
| Excess full front moment | −0.00161 | −0.00195 |
| Excess full middle moment | −0.00100 | +0.00083 |
| Excess full hind moment | +0.00207 | +0.00123 |

Net load decreased slightly in both histories, well below the 0.01 target. Excess lateral torque actually increased slightly in both controllers. Shared had a small paired lateral moment advantage of +0.00050 over local but failed the paired drift test. Compared with instantaneous A114 yield, shared and local drift reductions changed by −0.00704 and −0.00015 rad, and lateral moment reductions by −0.00177 and −0.00270 body weight × mm. Median absolute H yaw was 0.19946 and 0.19867 rad versus 0.21800 sham. Absolute N yaw was 0.05651 and 0.05825 versus 0.05967. Reducing yaw in both histories did little to distinguish the extra rotation after steering.

### Balance and odour steering

| Controller | Left correct | Right correct | Lowest up | Lowest forward ratio |
|---|---:|---:|---:|---:|
| Sham | 55/67 | 60/68 | 0.8377 | 1.0000 |
| Shared | 55/67 | 59/68 | 0.8385 | 0.9979 |
| Local | 55/67 | 59/68 | 0.8384 | 0.9963 |

Shared lost one correct right turn. Local lost two and gained one. Left classifications were unchanged. Median cue-aligned losses for left and right were −0.02362 and +0.00120 rad with sharing, −0.02312 and +0.01054 locally. Across all six active groups the median paired minimum-up loss was negative, peak step ratios were at most 1.001, path ratios exceeded 0.997 and support ratios exceeded 0.999.

### Audit and next test

All 135 reversals were retained, including the six with insufficient walking for drift scoring. All replay and reconstruction checks passed. Maximum force error was 7.11 × 10⁻¹⁵, maximum relative wrench error was below 7.12 × 10⁻¹⁶ and the largest additional joint step was below 0.00043 rad. All 53 distinct checks passed. These findings apply to this hand-set pooling rule on reused histories.

**Proposed A116.** Trace whether sensed body rotation and the current motor command can distinguish residual turning from intended steering. First test the signals on both sides and gait phases, including pauses. Then consider a corrective response only if those signals separate the two cases without cue timing or a reference replay. A115 gives no evidence that simply averaging front loads accomplishes that distinction.

## How to read the comparison

Both reflexes use a 50 ms sliding window, including shorter windows at the start of a walking bout. A bin with contact counts once regardless of how many tarsal segments touch. Each leg contributes one mean to the shared estimate when it has samples, so a foot spending longer on the ground gets no extra weight. If one leg alone has recent contact the estimates agree. If the feet recently felt equal and opposite loads, the shared request is zero even when they took turns supporting the body. Only a foot grounded during the last completed bin can receive a new nonzero request.

The *measured* net load instead uses simultaneous forces at each millisecond. If L and R are signed leftward forces, the three measurements are |L + R|, |L| + |R| − |L + R| and (|L| + |R|)/2 for net, cancelling and per-foot load. A zero net force can still produce torque if forces act at different distances from the centre of mass. This is why the moment test is separate.

A request opportunity is one foot on one walking millisecond after a walking bin with contact. Bilateral means both feet have measurements in memory. Changed means the shared and local rules applied to the **same recorded forces** differ by more than 10⁻¹² mm after saturation. The delivery criterion uses the shared trajectory. In contrast, comparisons of drift, forward progress, balance and turning use each controller's actual resulting movement.

As in [A114](phase2-a114.md), positive yaw is rightward. The drift gap is H yaw minus N yaw. A reduction is sham minus intervention, paired within the turn before computing the median. Later yaw needs walking beyond 100 ms. Original [A81](phase2-a81.md) sensory recordings and steering commands stay fixed in S. Rewinding prevents one intervention from changing the next turn's starting state. This tests immediate control on development recordings. It cannot establish sustained navigation in a changing plume or show that the model learned the rule.

## Reproduction and data

Using the body environment from the repository root, repeat the simulations with the following commands.

```sh
export PYTHONPATH=src OPENBLAS_NUM_THREADS=1
for seed in $(seq 657001 657016); do
  python experiments/06_autonomy/shared_load.py "$seed" || exit 1
done
```

With the same exports in the analysis environment, run `python experiments/06_autonomy/shared_load_report.py` to rebuild the archives and tables from those simulations. To verify the published archives directly and replot the figure, use the commands below.

```sh
python -m pytest -q experiments/06_autonomy/shared_load_checks.py
python experiments/06_autonomy/shared_load_figure.py
```

[Neutral traces](phase2-a115-N.npz) · [Previously steered traces](phase2-a115-H.npz) · [Odour steering traces](phase2-a115-S.npz) · [Validation](phase2-a115-validation.csv) · [Turn measures](phase2-a115-turns.csv) · [Load and memory by turn](phase2-a115-details.csv) · [Coverage](phase2-a115-coverage.csv) · [Paired reductions](phase2-a115-pairs.csv) · [Safety](phase2-a115-safety.csv) · [Steering](phase2-a115-steering.csv) · [Arm criteria](phase2-a115-gates.csv) · [Coordination test](phase2-a115-coordination.csv)

Trace keys and units follow A114. The turns table retains the per-foot load column. Join the details table on seed, epoch, history and arm for the net and cancelling terms. In the pairs table, N_net and H_net measure net load reductions, while N_load_change and H_load_change measure per-foot load reductions. The A114 comparison columns subtract instantaneous yield's reduction within the same turn.
