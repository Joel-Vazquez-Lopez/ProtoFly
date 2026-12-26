# 49za · Does the memory transfer to a weaker odour?

## Plan before running

The 49z response passed the main output test at the trained intensity, but the body did not turn further toward the rewarded source reliably. A moving fly encounters different concentrations. Test one untrained intensity on independent seeds before designing a controller around the memory.

Freeze all 49z training records, local prototypes, eligible targets, reward history, depression and timing. Use new seeds 490101–490106, both odours and both source sides. Halve every odour rate together (identity 50/10 Hz, common 25/5 Hz) to keep the 5:1 lateral ratio and 2:1 mixture ratio. Keep all other movement settings, including the diagnostic four-edge removal, ×5 KC scale, 50 Hz BPN drive and direct training reward. No further fitting. Compare no change, DM1 rewarded and DM4 rewarded. The 49z balanced control had no eligible effects on the original test. Count its activations here too.

For each assignment require ≥30% reduction of pooled rewarded MBON output, absolute change <10% for the other odour and fewer rewarded spikes on ≥10/12 trials. Verify exact KC and motor prefix agreement within each pair. Require no activations under the alternating control or run it explicitly and require absolute changes <10%. Require both assignments for intensity transfer. Report activation frequencies separately from output and check all no-change trials against baseline.

Replay all 72 recorded sequences in NeuroMechFly, even if the spike gate fails. Use the unchanged [49z body](49z-body.md) criteria for preservation and directional transfer. Source sides share seeds. This is a fixed intensity shift, not a closed loop. A failure identifies a boundary at this intensity. Do not select another intensity or threshold on these trials.

## Result · 26 December 2026

**The pooled spike test passed at half strength. Steering preservation and directional transfer failed.** The algorithm and training records from 49z were frozen. No observations from the new seeds were used to adjust weights or thresholds.

| Reward | DM1 spikes | DM4 spikes | Rewarded drop | Unrewarded change | Rewarded trials lower |
|---|---:|---:|---:|---:|---:|
| Baseline | 3,345 | 3,111 | — | — | — |
| DM1 | 1,729 | 2,917 | 48.31% | −6.24% | 12/12 |
| DM4 | 3,345 | 1,847 | 40.63% | 0.00% | 12/12 |

The pooled result hides interference on some trials. For instance, on 490102 left, DM1 reward reduced the unrewarded DM4 count from 254 to 160 (−37.0%). At half strength the DM1 detector activated on 194/204 possible rewarded target observations and 64/204 unrewarded observations. The DM4 detector activated on 124/204 and 4/204 respectively. The alternating control had zero activations, so it required no extra simulation under the plan. All baseline prefix and unchanged-weight checks passed.

### Paired target spikes

Each entry is DM1 / DM4. Sides share one seed.

| Seed and side | Baseline | DM1 reward | DM4 reward |
|---|---|---|---|
| 490101 L | 309 / 261 | 153 / 235 | 309 / 138 |
| 490101 R | 254 / 256 | 141 / 275 | 254 / 160 |
| 490102 L | 237 / 254 | 134 / 160 | 237 / 215 |
| 490102 R | 264 / 264 | 167 / 253 | 264 / 140 |
| 490103 L | 283 / 274 | 151 / 274 | 283 / 152 |
| 490103 R | 320 / 254 | 150 / 264 | 320 / 127 |
| 490104 L | 324 / 264 | 151 / 185 | 324 / 215 |
| 490104 R | 267 / 277 | 143 / 263 | 267 / 148 |
| 490105 L | 293 / 250 | 148 / 250 | 293 / 127 |
| 490105 R | 301 / 224 | 139 / 239 | 301 / 138 |
| 490106 L | 230 / 281 | 117 / 246 | 230 / 149 |
| 490106 R | 263 / 252 | 135 / 273 | 263 / 138 |

### Physical replay

Correct turns were 17/24 at baseline, 18/24 with DM1 rewarded and 16/24 with DM4 rewarded. The main weakness was left-source DM4, with just 1/6 correct in all three conditions. The path and upright criteria passed. Numbers below are radians toward the source, so a positive value is correct on either side.

| Condition | Test and side | Six turns (rad) | Mean | Correct | Path (mm) | Min up | Gate |
|---|---|---|---:|---:|---:|---:|---|
| baseline | DM1 L | -0.50, +1.23, +1.85, +1.54, -0.20, +0.85 | +0.795 | 4/6 | 13.73 | 0.923 | fail |
| baseline | DM1 R | +1.21, +1.39, +1.65, +1.72, +1.51, +0.58 | +1.345 | 6/6 | 12.46 | 0.905 | pass |
| baseline | DM4 L | -1.58, -1.54, +1.36, -1.87, -0.96, -0.64 | -0.871 | 1/6 | 13.95 | 0.923 | fail |
| baseline | DM4 R | +1.22, +1.09, +0.31, +1.79, +1.39, +1.74 | +1.254 | 6/6 | 13.18 | 0.916 | pass |
| local_DM1 | DM1 L | +0.06, +2.11, -0.32, +0.59, +1.42, +1.52 | +0.897 | 5/6 | 13.82 | 0.923 | pass |
| local_DM1 | DM1 R | +1.79, +1.52, +1.64, +1.77, +1.49, +1.30 | +1.586 | 6/6 | 12.03 | 0.924 | pass |
| local_DM1 | DM4 L | -1.46, -0.72, +1.36, -1.59, -0.96, -1.27 | -0.774 | 1/6 | 13.67 | 0.907 | fail |
| local_DM1 | DM4 R | +1.34, +1.12, +0.59, +1.79, +1.21, +1.60 | +1.274 | 6/6 | 13.13 | 0.923 | pass |
| local_DM4 | DM1 L | -0.50, +1.23, +1.85, +1.54, -0.20, +0.85 | +0.795 | 4/6 | 13.73 | 0.923 | fail |
| local_DM4 | DM1 R | +1.21, +1.39, +1.65, +1.72, +1.51, +0.58 | +1.345 | 6/6 | 12.46 | 0.905 | pass |
| local_DM4 | DM4 L | -1.23, -1.35, +0.82, -0.37, -1.27, -1.38 | -0.797 | 1/6 | 14.43 | 0.923 | fail |
| local_DM4 | DM4 R | +1.39, +1.06, -0.62, +1.67, +1.37, +1.16 | +1.005 | 5/6 | 13.28 | 0.908 | pass |

Mean matched-minus-opposite yaw for DM1 was +0.171 rad (+0.101 left, +0.241 right), but only 8/12 pairs were positive. For DM4 it was −0.146 rad (−0.023 left, −0.270 right), 4/12 positive. The [motor audit](49zb-motor.md) checks the neural direction before the controller.

### Reproduce

After [49z](49z-context.md#reproduction), run the frozen conditions, [spike analysis](../experiments/05_learning/49za_transfer.py) and [physical replay](../experiments/05_learning/49z_body.py). The runner always loads training activity from the original full-strength baseline.

```sh
export PYTHONPATH=src
.venv/bin/python experiments/05_learning/49z_trials.py baseline,local_DM1,local_DM4 --transfer
.venv/bin/python experiments/05_learning/49za_transfer.py
.venv-body/bin/python experiments/05_learning/49z_body.py --transfer
```
