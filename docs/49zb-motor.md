# 49zb · Where does the directional advantage fail?

## Plan before analysis

The 49z physical test did not find a consistent reward advantage. Use the existing 49z and 49za recorded motor windows and body traces. For each intensity and odour separately, compare matched versus opposite reward. Define positive as turning toward the source, so right-source signals change sign. Pair by seed and side. Do not select out individual trials.

Report three stages per trial over the same 900 ms. Use total DNa02 L−R spikes, the mean gated and filtered command using the [49l controller approximation](49l-controller.md) starting walking, and net thorax yaw. Require a positive paired difference on ≥10/12 trials, positive means on both sides and an overall mean advantage of ≥5 spikes, ≥0.05 command units and ≥0.10 radians, respectively. These hand-set thresholds reflect the earlier tests. Report the first failing stage for each odour and intensity. Each pair of sides shares a seed.

Check that actual and simulated command windows agree on the source of the data by verifying stored motor arrays against their neural files. Report the fraction of unfiltered commands at saturation (absolute 0.4 × DNa02 difference ≥1), and the walking fraction. Treat saturation as descriptive. It cannot explain a failure already present in the raw neural comparison. No new controller parameters, retraining or simulation.
