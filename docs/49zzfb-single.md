# 49zzfb · Can one contact identify the taste panel?

## Plan before analysis

Use the six 49zzfa representations and exactly its original bp and bs training contacts. Freeze an independent nearest-centroid rule per representation with the signed template equal to the difference between training means. Center at the midpoint of the two training centroids. Score the sign of each held-out co and cs contact without access to the other contact in its pair. Ties count as errors. Use the same delayed ten bins, no additional scaling or parameter search. Require the full paired Gram matrices to match 49zzfa.

For each panel in each cohort require ≥7/8 correct with ≥3/4 per initial reward. For a second gate use all 65,536 within-history label swaps, testing total correct on the 32 individual contacts against the maximum over the same five representations as 49zzfa. Require adjusted p ≤0.05. Evaluate CB0573 separately and require it to pass. Report all outcomes including ties. These held-out histories already informed the paired interpretation, so this is a retrospective extension. If any upstream group passes, test against absence of taste on the same histories without retraining. A paired or single-contact decoder does not establish native reinforcement.

## Results

All paired Gram matrices matched 49zzfa. On individual contacts the two-hop population, GNG input to the 51 recipients and GNG input to right LAL119 each classified 32/32 correctly, 8/8 per panel in both cohorts with adjusted p = 1/65,536. The separate CB0573 control also scored 32/32. There were no ties. The direct population scored 19/32 (adjusted p = 0.414) and the recipients' output spikes 18/32 (p = 0.612). Both failed the consistency requirement.

The learned midpoint uses labels from the original training histories. No test observation depends on its partner when scored. This remains an external readout of modeled panel identity, with no change to the fly or its behavior. [Absence control](49zzfc-absence.md)

Run 49zzfb_single.py. [Single-contact Gram matrices](49zzfb-replay.npz) · [Margins](49zzfb-scores.csv) · [Summary](49zzfb-summary.csv)
