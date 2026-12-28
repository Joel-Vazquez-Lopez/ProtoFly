# 49zzfd · Can a small set of spiking inputs distinguish a single encounter?

## Plan before analysis

Use the three frozen GNG sources from 49zzex, right and left CB0225 and left CB0480. Verify their identities and fixed signs. Compare each cell, the CB0225 pair and the trio. Count emitted spikes from contact onset to 100, 250, 500 and 1,000 ms, half-open intervals. Use simple sums, no bin weighting. Calibrate the threshold once per group and duration as the midpoint of the original bp and bs mean LB3c and LB3d counts. Require LB3c to be higher. Ties with the midpoint count as errors. Retain all groups and durations. Reconcile original late count differences with the 49zzex weight products.

Test original and reseeded bp and bs separately as development checks. Require ≥7/8 correct per panel and ≥3/4 per initial reward within every set and the same gates on co and cs for LB3c, LB3d and omission separately. Require one-sided paired label-swap p ≤0.05 on co and cs LB3c versus LB3d, using the maximum over all 20 tests. Omission gates are descriptive. Prefer the shortest passing duration, then fewest sources, then the largest minimum signed count margin on original training trials, then group name. The groups derive from earlier exploration, and the same contacts have been inspected before. Independent perturbations are needed before behavioral integration. These are externally calibrated rules. No default edits.

## Results

Sixteen of twenty combinations passed. The preferred rule counted spikes from left CB0480 (720575940639285949) in the first 100 ms. Its training midpoint of 4.40625 corresponds to a minimum of five spikes. This cell classified all 32 co and cs panel contacts correctly and rejected all 16 omissions. The corrected paired p was 1/65,536. Across the four development sets its counts were 6–10 on LB3c and 0–2 on LB3d. In co and cs the respective ranges were 7–9 and 0–2. Omission counts were all zero.

At 100 ms the trio also passed. Left and right CB0225 alone and the pair each scored 27/32 on the transferred panels and failed consistency. At 250 ms only right CB0225 failed the combined gates. Every 500 and 1,000 ms rule passed. These small readouts are calibrated from selected sources. Left CB0480 has an inhibitory connection to right LAL119. Its spike count does not itself demonstrate delivery of reward to PAM.

Run 49zzfd_sources.py. [Replay](49zzfd-replay.npz) · [Counts](49zzfd-counts.csv) · [All comparisons](49zzfd-summary.csv) · [Receptor subsets](49zzfe-halves.md)
