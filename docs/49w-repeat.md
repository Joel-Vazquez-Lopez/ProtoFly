# 49w · Fresh replication of the stronger blend and count rule

## Plan before running

Repeat [49t](49t-stronger.md) at the identical 50/10 Hz common and 100/20 Hz identity rates on 49801–6. Keep the four-edge lesion, BPN drive, ×5 KC scale, gait and all controller parameters fixed. Use [49o](49o-lateral.md) and [49s](49s-body.md) gates for steering and body respectively, including ≥5/6 correctly signed yaw changes per side per odour. Evaluate the [49v](49v-rates.md) count rule on these fresh recordings with the same six training pairs (first three seeds, both sides) and six held-out pairs (last three seeds, both sides). No previous trial contributes to training or evaluation.

For both reward assignments require ≥10 points mean difference, correct sign in all six held-out pairs, both side means positive, worst of 20 balanced absolute gaps <5 points and weaker consistent gap ≥5 points above that worst case. Report the 49r binary rule descriptively on the same recordings. Require the count, motor and physical gates together. Report a secondary pooled 49t and 49w yaw tally for each side without changing either test. A pass would justify a whole-brain weight-expression test, not a learned-choice claim. A failure would prioritise the failed stage before more tuning.

## Result · 26 December 2026

**All three gates passed on fresh seeds.** Both odours steered the brain in the correct direction and all 24 recorded spike sequences turned the simulated body correctly. The count-based input gaps were 12.76 and 13.98 percentage points. The weight changes were calculated offline. These turns were driven by the baseline model without learning. [49x](49x-expression.md) tests what happens when the new weights are applied in the brain.

![First and fresh 50/10 Hz body trajectories](49w-trajectories.png)

Across 49t and 49w the secondary heading tally was DM1 left 12/12, right 12/12, DM4 left 10/12, right 12/12. The two misses were both in the earlier DM4 left condition. These are repeated trials of one model. Source sides share seeds. The earlier failed condition remains a failure.

### Steering and physical results

| Source | DNa02 L | DNa02 R | DNg100 L | DNg100 R | Mean L−R | Walking | Gated turn | Active KCs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DM1 L | 102.33 | 30.83 | 57.50 | 51.50 | +71.50 | 100% | +0.774 | 6.55% |
| DM1 R | 34.17 | 89.00 | 36.00 | 29.50 | −54.83 | 99.1% | −0.681 | 7.09% |
| DM4 L | 88.17 | 43.33 | 52.50 | 47.83 | +44.83 | 100% | +0.555 | 6.49% |
| DM4 R | 43.00 | 85.83 | 38.00 | 31.67 | −42.83 | 99.1% | −0.487 | 7.02% |

Left-source minus right-source contrasts were +125, +124, +115, +136, +131, +127 for DM1 and +82, +103, +95, +95, +73, +78 for DM4.

| Condition and side | Six yaw changes (rad) | Mean yaw | Correct | Mean path (mm) | Min up | Gate |
|---|---|---:|---:|---:|---:|---|
| 49w_DM1 L | +1.77, +1.96, +1.91, +2.02, +1.79, +1.41 | +1.810 | 6/6 | 12.55 | 0.940 | pass |
| 49w_DM1 R | -1.24, -1.54, -1.81, -1.69, -1.77, -1.38 | -1.571 | 6/6 | 11.89 | 0.916 | pass |
| 49w_DM4 L | +1.10, +1.41, +0.73, +1.29, +1.05, +0.97 | +1.093 | 6/6 | 14.13 | 0.927 | pass |
| 49w_DM4 R | -1.41, -1.66, -1.29, -1.12, -0.93, -1.23 | -1.272 | 6/6 | 13.10 | 0.919 | pass |

### Held-out input proxy

| Reward | DM1 removed | DM4 removed | Gap left / right (points) | Paired gaps in seed order, left then right |
|---|---:|---:|---:|---|
| DM1 | 21.14% | 8.38% | 13.33 / 12.18 | 14.18, 11.56, 13.21, 12.32, 12.61, 12.68 |
| DM4 | 3.77% | 17.75% | 13.76 / 14.20 | 13.33, 14.56, 13.60, 14.46, 14.36, 13.59 |

Worst absolute balanced gap over all 20 schedules was 0.79 points. The weaker consistent gap exceeded it by 11.97 points. The binary activity rule still missed the 10-point input gate with gaps of 6.18 and 8.77 points. Only three independent seeds contribute to each held-out mean.

### Reproduce

After [49t](49t-stronger.md), use the [fresh runner](../experiments/05_learning/49w_repeat.py) for the brain, the 42c gait and 49s environment for the body, then generate the report.

```sh
for condition in DM1 DM4; do
  PYTHONPATH=src .venv/bin/python experiments/05_learning/49w_repeat.py "$condition"
  PYTHONPATH=src .venv-body/bin/python experiments/05_learning/49s_body.py "49w_$condition"
done
.venv/bin/python experiments/05_learning/49w_repeat.py report
.venv/bin/python experiments/05_learning/49s_plot.py
```
