# 49zb · Where does the directional advantage fail?

## Plan before analysis

The 49z physical test did not find a consistent reward advantage. Use the existing 49z and 49za recorded motor windows and body traces. For each intensity and odour separately, compare matched versus opposite reward. Define positive as turning toward the source, so right-source signals change sign. Pair by seed and side. Do not select out individual trials.

Report three stages per trial over the same 900 ms. Use total DNa02 L−R spikes, the mean gated and filtered command using the [49l controller approximation](49l-controller.md) starting walking, and net thorax yaw. Require a positive paired difference on ≥10/12 trials, positive means on both sides and an overall mean advantage of ≥5 spikes, ≥0.05 command units and ≥0.10 radians, respectively. These hand-set thresholds reflect the earlier tests. Report the first failing stage for each odour and intensity. Each pair of sides shares a seed.

Check that actual and simulated command windows agree on the source of the data by verifying stored motor arrays against their neural files. Report the fraction of unfiltered commands at saturation (absolute 0.4 × DNa02 difference ≥1), and the walking fraction. Treat saturation as descriptive. It cannot explain a failure already present in the raw neural comparison. No new controller parameters, retraining or simulation.

## Result · 26 December 2026

**The first measured failure is already at DNa02 for both odours at both intensities.** The conditional memory reduces target MBON spikes, but switching reward does not reliably increase source-directed steering spikes. At full strength DM4 has a large average benefit for left sources and a negative one for right sources. The body shows the same asymmetry. This analysis does not identify a causal relay or exclude effects on other behaviours.

Paired changes are matched minus opposite reward in the direction of the source. Positive values indicate more steering toward the source. Spikes are totals over 900 ms, command is the mean filtered turn while gated (zero when stopped) and yaw is in radians. All stored body inputs matched their neural files.

| Test | Odour | Stage | Mean advantage | Left / right | Positive pairs | Gate |
|---|---|---|---:|---:|---:|---|
| 49z | DM1 | Spikes | -4.333 | -6.667 / -2.000 | 6/12 | fail |
| 49z | DM4 | Spikes | +7.000 | +19.333 / -5.333 | 4/12 | fail |
| 49z | DM1 | Command | -0.043 | -0.047 / -0.039 | 3/12 | fail |
| 49z | DM4 | Command | +0.075 | +0.247 / -0.096 | 4/12 | fail |
| 49z | DM1 | Yaw | -0.101 | -0.038 / -0.165 | 2/12 | fail |
| 49z | DM4 | Yaw | +0.245 | +0.670 / -0.180 | 4/12 | fail |
| 49za | DM1 | Spikes | -0.750 | -6.167 / +4.667 | 5/12 | fail |
| 49za | DM4 | Spikes | +1.417 | +4.000 / -1.167 | 5/12 | fail |
| 49za | DM1 | Command | +0.022 | -0.048 / +0.093 | 7/12 | fail |
| 49za | DM4 | Command | +0.015 | +0.062 / -0.033 | 6/12 | fail |
| 49za | DM1 | Yaw | +0.171 | +0.101 / +0.241 | 8/12 | fail |
| 49za | DM4 | Yaw | -0.146 | -0.023 / -0.270 | 4/12 | fail |

| Intensity | Reward | Saturated commands | Walking windows |
|---|---|---:|---:|
| Full | Baseline | 68.06% | 100% |
| Full | DM1 | 65.74% | 99.77% |
| Full | DM4 | 67.59% | 99.31% |
| Half | Baseline | 54.86% | 99.54% |
| Half | DM1 | 56.94% | 100% |
| Half | DM4 | 56.25% | 99.54% |

The controller often clips turns. Changing the clip threshold alone would leave the missing directional effect in the raw spikes unresolved. A future test should distinguish reward effects on approach, stopping and source sampling without assuming that more turning always means a stronger preference.

Run the [stage comparison](../experiments/05_learning/49zb_motor.py) with `python experiments/05_learning/49zb_motor.py` after both physical replays. No new trials or controller fitting are required.
