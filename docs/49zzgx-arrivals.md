# 49zzgx · Does reward information reach right PAM11 through positive inputs?

## Plan before analysis

For the common 49zzgw leader, reconstruct each positive source's arriving counts, summed weighted drive and isolated excitatory peak from the 112 archived 49zzfs contacts. Verify total drive and peak within 1e-7 of the archive. Check LB3c minus LB3d separately on A, B and full panels, plus full LB3c minus omission. Require a consistent sign with ≥7/8 strict paired wins including ≥3/4 per initial reward in each cohort for all four comparisons. Report increases and decreases, ties, group means and peak ranges. As a diagnostic only, check whether any single constant threshold on total excitatory peak can meet 49zzfs reliability with zero control detections. If none can, avoid a gain-only rescue at this source. Positive arrivals exclude inhibition and are not measured voltage.

## Results · only right LHAD1b5 contributed

All 112 total drives and peak values reproduced the archive. Of 12 positive sources, only [right LHAD1b5](49zzfu-sources.csv) (720575940624282367) contributed arrivals. Mean LB3c vs LB3d counts were 4.375 vs 4.500 on A, 3.9375 vs 4.5625 on B and 4.000 vs 3.5625 on full panels. Omission averaged 3.8125. Neither counts, weighted drive nor peak passed the consistency test in either direction.

The largest control peak was 0.300136, also the maximum across all contacts. A strict threshold there detected 0/48 LB3c contacts. Any lower threshold admits a control. Scaling this isolated signal alone cannot give selective firing under the stated rule. The calculation excludes inhibition and recurrent changes. It does not test a gain change in the live network.

Next trace the signed inputs to right LHAD1b5 to distinguish missing reward information from cancellation at that cell. Keep the 12-target behavioral reference and the external update labeled separately.

Run experiments/05_learning/49zzgx_arrivals.py. [Input contrasts](49zzgx-inputs.csv) · [Threshold](49zzgx-threshold.csv)
