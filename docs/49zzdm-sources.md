# 49zzdm · Are the dominant sources taste-sensitive or lateralized?

## Plan before analysis

Use the four distinct leading sources identified in 49zzdl, bilateral CRE011 and SMP177. Retrieve their spikes in all 64 contact recordings. Verify full-window source contributions to every active PAM target against 49zzdl. Repeat the 49zzdk directional test on their counts for ten fixed 100 ms bins and the full contact. Require the same source, bin and direction to show a mean gain ≥1 spike, positive in ≥7/8 and ≥3/4 per initial reward separately for every cohort and seed, exceeding within-panel noise by the same criterion as 49zzdk. Report activity, late CB0573 direct connectivity and structural positive and negative inputs from stimulated panel roots.

Stratify 49zzdl overlap by same versus opposite target hemisphere. Call overlap lateralized if the same-side median exceeds the cross-side median by ≥0.20 in each of four sets. Report top-source side alignment for all eight targets. If the source timing tests fail, identify whether these sources are already firing before contact by a separate paired recording. If any pass, track propagation from that source to its downstream targets.

## Results

No source passed a directional contrast across all four sets. Of 88 comparisons, 86 never passed and two passed once. Mean full-contact counts across all windows were 133.28 and 118.22 for right and left SMP177 and 145.22 and 108.80 for right and left CRE011. Minimum counts were 126, 109, 134 and 93 respectively. No direct signed edges from the two detector cells or either stimulated panel reached these four roots.

All eight targets had a same-side leading source. However, the median overlap advantage within a hemisphere was only 0.019 and 0.021 in bp and 0.015 and 0.016 in bs, below 0.20. Strong side alignment of the leading source did not extend to broad sharing of input.

[Direct links](49zzdm-links.csv) · [Overlap](49zzdm-overlap.csv) · [Replay](49zzdm-replay.npz) · [Timing](49zzdm-summary.csv) · [Approach recordings](49zzdn-before.md). Run `.venv/bin/python experiments/05_learning/49zzdm_sources.py`. The replay follows the 49zzdk axes using the four source roots.
