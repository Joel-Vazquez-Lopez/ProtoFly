# 49t · Stronger common odour component

## Plan before running

The 20/4 Hz mixture in [49r](49r-mixture.md) passed both memory proxy checks and DM1 steering. DM4's left-source signal remained negative. Test one stronger mixture on new seeds 49701–6. Drive the same common cells at 50/10 Hz, half the 100/20 Hz identity drive, preserving lateral contrast. This is a hand-set engineering choice informed by 49r. No sweep or further rate selection in this test.

Keep the [49o](49o-lateral.md) steering gates, the [49r](49r-mixture.md) training and held-out memory gates and the [49s](49s-body.md) body gates unchanged. Use six seed pairs per odour, training the proxy on both sides for seeds 1–3 and testing both sides for 4–6. Run every body replay regardless of neural pass. Require all gates in both odours to call the combination usable for further development. Report partial successes separately. These are fixed-input trials, without feedback, reward-dependent brain updates or learned approach.

## Result · 26 December 2026

**Joint test failed.** Both odours passed the neural steering test. The body turned correctly in 22/24 trials, but DM4 left was 4/6 against the required 5/6. Both input gaps were below 10 points. The stronger common input supported steering while the measured identity signal weakened relative to 49r. These are different seed sets, so the comparison is descriptive.

![Steering trajectories at both strengths and in the broad control](49t-trajectories.png)

### Neural commands

| Source | DNa02 L | DNa02 R | DNg100 L | DNg100 R | Mean L−R | Walking | Gated turn | Active KCs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DM1 L | 98.17 | 30.50 | 53.67 | 48.50 | +67.67 | 100% | +0.752 | 6.44% |
| DM1 R | 35.83 | 91.17 | 38.17 | 31.50 | −55.33 | 100% | −0.650 | 7.39% |
| DM4 L | 81.83 | 51.50 | 49.33 | 42.33 | +30.33 | 100% | +0.387 | 6.36% |
| DM4 R | 41.33 | 94.33 | 35.50 | 30.33 | −53.00 | 100% | −0.568 | 7.03% |

Left-source minus right-source contrasts were +96, +129, +130, +134, +128, +121 for DM1 and +87, +38, +106, +95, +103, +71 for DM4.

### Body replay

| Condition and side | Six yaw changes (rad) | Mean yaw | Correct | Mean path (mm) | Min up | Gate |
|---|---|---:|---:|---:|---:|---|
| 49t_DM1 L | +1.50, +1.79, +1.62, +2.16, +1.62, +1.70 | +1.731 | 6/6 | 12.67 | 0.932 | pass |
| 49t_DM1 R | -1.47, -1.72, -1.48, -1.69, -1.62, -1.61 | -1.597 | 6/6 | 12.44 | 0.920 | pass |
| 49t_DM4 L | +1.36, -0.81, +1.40, +2.08, +1.51, -0.75 | +0.799 | 4/6 | 14.16 | 0.916 | fail |
| 49t_DM4 R | -1.74, -1.18, -1.04, -1.50, -1.49, -1.71 | -1.442 | 6/6 | 12.75 | 0.923 | pass |

### Held-out KC input proxy

Both assignments favoured the rewarded odour on all six pairs. DM1 reward produced a 5.73-point gap and DM4 reward a 9.09-point gap. Each entry below gives DM1 / DM4 input removed. The alternating control gap was 0.19 points. [49u](49u-controls.md) checks all balanced schedules and [49v](49v-rates.md) tests spike counts.

| Seed and side | DM1 reward | DM4 reward | Alternating |
|---|---:|---:|---:|
| 49704 L | 8.53% / 1.06% | 0.11% / 8.45% | 0.84% / 0.25% |
| 49704 R | 6.13% / 0.95% | 0.71% / 10.35% | 0.89% / 0.99% |
| 49705 L | 6.47% / 1.19% | 0.23% / 9.08% | 0.63% / 0.27% |
| 49705 R | 6.25% / 0.73% | 0.66% / 10.69% | 0.85% / 1.04% |
| 49706 L | 6.34% / 1.12% | 0.07% / 8.68% | 0.67% / 0.26% |
| 49706 R | 6.28% / 0.61% | 0.68% / 9.74% | 0.89% / 0.84% |

Use the [49r runner](../experiments/05_learning/49r_mixture.py) and [49s body environment](49s-body.md).

```sh
for condition in DM1 DM4 report; do
  PYTHONPATH=src .venv/bin/python experiments/05_learning/49r_mixture.py "$condition" --stronger
done
PYTHONPATH=src .venv-body/bin/python experiments/05_learning/49s_body.py 49t_DM1 49t_DM4
.venv/bin/python experiments/05_learning/49s_plot.py
```
