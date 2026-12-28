# 49zzfb · Can one contact identify the taste panel?

## Plan before analysis

Use the six 49zzfa representations and exactly its original bp and bs training contacts. Freeze an independent nearest-centroid rule per representation with the signed template equal to the difference between training means. Center at the midpoint of the two training centroids. Score the sign of each held-out co and cs contact without access to the other contact in its pair. Ties count as errors. Use the same delayed ten bins, no additional scaling or parameter search. Require the full paired Gram matrices to match 49zzfa.

For each panel in each cohort require ≥7/8 correct with ≥3/4 per initial reward. For a second gate use all 65,536 within-history label swaps, testing total correct on the 32 individual contacts against the maximum over the same five representations as 49zzfa. Require adjusted p ≤0.05. Evaluate CB0573 separately and require it to pass. Report all outcomes including ties. These held-out histories already informed the paired interpretation, so this is a retrospective extension. If any upstream group passes, test against absence of taste on the same histories without retraining. A paired or single-contact decoder does not establish native reinforcement.
