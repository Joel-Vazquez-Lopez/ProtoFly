# 49zzfr · Does the PAM time pattern transfer?

## Plan before analysis

From the verified matched events use all 307 PAM endpoints and separately the two CB0573 sources as a positive control. Bin each cell at 100 ms for one second. Subtract each cell's mean over bins within each trial to remove count differences. Use the paired LB3c minus LB3d vector. Predict each history by its dot product with the mean difference from the other cohort and opposite subset. Require ≥7/8 strict positive scores and ≥3/4 per initial reward for every cohort and subset. Zero scores fail. Test the sum of all scores under all 65,536 within-history sign swaps, keeping A and B paired. Require one-sided p ≤0.05 for PAM and separately require control recovery. Repeat uncentered as a descriptive check. Failure does not exclude other temporal codes. If timing fails, prioritize the model assumptions that leave 299 endpoints silent over further timing searches.

## Results · centered comparison failed its control

PAM scored 5, 7, 5 and 3 wins out of eight for co A, co B, cs A and cs B (p = 0.648). The centered CB0573 control scored 6, 1, 4 and 5 (p = 0.648). The primary test therefore cannot establish absence of a temporal code. Retaining counts gave 4, 7, 5 and 3 for PAM (p = 0.560) and 8/8 throughout for CB0573 (p = 2/65,536). The contact histories overlap earlier analyses. A paired test does not implement native single-contact reward detection.

Scores use integer scaling. Centered vectors are multiplied by ten, and both reference sums omit division by eight. These positive factors preserve signs and permutation ranks. The sign test assumes exchangeability within history under the null.

Next compare silent and active PAM cells under matched contact and omission, separating absent excitatory arrivals from arrivals insufficient to elicit spikes. Use previous voltage and drive checks to avoid repeating gain sweeps.

Run 49zzfr_transfer.py using the [49zzfn events](49zzfn-replay.npz). [Scores](49zzfr-scores.csv) · [Summary](49zzfr-summary.csv)
