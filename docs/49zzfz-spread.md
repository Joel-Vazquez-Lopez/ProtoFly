# 49zzfz · How far does the programmed update spread?

## Plan before analysis

Use the verified 49zzcs traces and 49zzfy edge order. Reproduce the gain-four clipped multiplier before and after each contact using the production scale function. Require exact agreement with 1 minus 0.8 times the clipped 40-fold trace. Verify all next-trial starting multipliers within a branch including restored forks. Separate projected final updates with no subsequent recorded trial from updates actually followed by another episode.

Count changed pairs (absolute multiplier change above 1e-12), decreases and increases, distinct KCs, target MBONs and target sides. Identify KCs changing more than one MBON type and those changing targets both with and without a direct edge from an active PAM. Report projected changes outside the active PAM footprint using either end and the shared partner criterion separately. Require all changing KCs to be restricted to one MBON type for type specificity and all changed edges to have at least one active endpoint contact for complete anatomical coverage. These are descriptive tests of the imposed update. Failing either is not proof of biological incompatibility. If changes are broad, quantify how much of the decision readout could still change under restricted updates using a fixed replay before considering a live test.

## Results · both specificity criteria failed

The model first scales selected KC weights by five. At each trial start 49zza_edges.Edges.apply sets one relative multiplier per KC across all its selected outputs. Gain four and the scale function give a multiplier between 0.2 and 1. All 148 next-trial transitions matched exactly, including each of the three continuations at eight forks.

The 132 updates with a recorded continuation changed 81,560 pair instances (41,149 decreases and 40,411 increases), counting each fork update once. 58,253 were outside the active either-end footprint. None shared the same active PAM at both ends. Of 30,179 changed KC instances, 24,297 affected several MBON types and 19,403 reached both directly covered and uncovered targets. Each contact projected changes across 21–27 targets on both sides. The 24 terminal updates projected another 14,936 changes without a recorded subsequent application. Instances repeat across episodes.

Run 49zzfz_spread.py. [Per-trial changes](49zzfz-spread.csv)
