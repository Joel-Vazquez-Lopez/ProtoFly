# 49zzfs · Why are 299 PAM endpoints silent?

## Plan before analysis

Use 64 49zzfj matched subset contacts in archive order and 48 co and cs full-panel and omission contacts from 49zzfa and 49zzfc. Keep the two protocols separate because their contact seeds differ. Verify subset endpoint counts against 49zzfq. For each of the 307 PAM endpoints replay only recorded positive inputs with the corrected fixed edges from 49zzeb, delay 1.8 ms and the 49zzei passive kernel, starting at rest at contact. Include post-contact emissions whose first voltage effect is strictly within one second. Check the filter against a direct recurrence and confirm count alignment. This diagnostic omits inhibition, resets, feedback and prior membrane state.

Partition the subset-silent endpoints by side into no positive edge, positive edges but no arrivals, positive arrivals but no peak above 7 mV, and at least one possible crossing. Repeat on LB3c alone. Compare to full-panel contacts and omission. Report actual output separately. Require a positive-only crossing on ≥7/8 LB3c histories with ≥3/4 per initial reward in each cohort and each subset and full panel, and no crossings on any LB3d or omission, to nominate a selective candidate. Apply the same rule to actual firing. If none pass, compare which cells receive input in the absence of stimulation and whether the effect of stimulation is distinguishable from baseline before proposing interventions.

## Results · no selective crossing

The 64 matched subset trials reproduced all 307 endpoint count totals. The direct recurrence matched the filter. Of the 299 silent cells, 26 lacked a positive edge, 109 had positive edges but no effective arrivals, 160 received excitation below the crossing criterion and four crossed at least once in positive-only replay. Considering LB3c alone moved two of those four below threshold. The same 299 cells remained silent in the full and omission contacts.

Nine endpoints crossed reliably on LB3c in passive replay and seven fired reliably in the actual recordings. None passed the specificity criterion. Earlier activity and inhibitory inputs are absent from this calculation. A crossing does not establish that removing inhibition would recruit the cell in the live network.

Run 49zzfs_silence.py. The replay stores source indices in 49zzei layout order and emission ticks. Metrics use 64 subset trials in 49zzfj order followed by 16 histories of full LB3c, full LB3d and omission. [Events](49zzfs-replay.npz) · [Metrics](49zzfs-metrics.npz) · [Cells](49zzfs-cells.csv) · [Partitions](49zzfs-summary.csv)
