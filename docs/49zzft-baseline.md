# 49zzft · Does excitation differ from omission?

## Plan before analysis

Use the matched full contacts and omissions only (16 histories, two cohorts) from 49zzfs. Compare positive input sum, peak from rest and measured output count. For each endpoint require positive mean and ≥7/8 strict LB3c wins with ≥3/4 per initial reward against both LB3d and omission in both cohorts. Report decreases symmetrically. Also report LB3c versus omission and LB3d versus omission separately. Check set overlap of cells with arrivals, crossings and firing under each condition. Identify the silent cells crossing in any protocol and whether they cross without stimulation.

To guard against searching 307 endpoints, for each metric compute each cell's minimum cohort mean difference divided by its pooled root mean square paired difference for LB3c against each control. For each comparison separately use all 65,536 within-history sign swaps and the maximum absolute-direction statistic across cells (larger of minimum positive and minimum negative cohort scores). Exclude zero denominators. Require family-adjusted p ≤0.05/6 on both comparisons plus the strict gate for confirmation. These retrospective paired swaps assume exchangeability under the null. If no endpoint qualifies, trace which excitatory sources are active without stimulation versus missing and prioritize the cause of the missing input.

## Results · no confirmed endpoint

Of 307 cells, 167 received positive input in all three full-contact conditions at least once and 131 received none in any. The same eight fired in all three conditions. No comparison against LB3d passed the strict gate for any metric. Two left PAM08 cells had consistent input decreases against omission alone (mean weighted differences −26.0625 and −33.5, adjusted p = 0.616 and 0.559). Neither qualified. Input sums use synaptic weight units and peaks are rounded to ten decimal places to remove numerical noise.

The four silent cells crossing in subset replay also crossed in at least one full-panel trial. Right PAM05 720575940626135122 crossed on all 112 replays, including all 16 omissions. Left PAM06 720575940608429835 crossed on four omissions. The two right PAM06 cells crossed on no omissions and on no subset LB3c contacts. Their full LB3c counts were one and zero. These crossings offer no reliable reward discriminator.

Run 49zzft_baseline.py. Columns cd, co and do report directions for LB3c versus LB3d, LB3c versus omission and LB3d versus omission respectively. [Scores](49zzft-scores.csv) · [Overlap](49zzft-overlap.csv)
