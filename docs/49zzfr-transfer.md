# 49zzfr · Does the PAM time pattern transfer?

## Plan before analysis

From the verified matched events use all 307 PAM endpoints and separately the two CB0573 sources as a positive control. Bin each cell at 100 ms for one second. Subtract each cell's mean over bins within each trial to remove count differences. Use the paired LB3c minus LB3d vector. Predict each history by its dot product with the mean difference from the other cohort and opposite subset. Require ≥7/8 strict positive scores and ≥3/4 per initial reward for every cohort and subset. Zero scores fail. Test the sum of all scores under all 65,536 within-history sign swaps, keeping A and B paired. Require one-sided p ≤0.05 for PAM and separately require control recovery. Repeat uncentered as a descriptive check. Failure does not exclude other temporal codes. If timing fails, prioritize the model assumptions that leave 299 endpoints silent over further timing searches.
