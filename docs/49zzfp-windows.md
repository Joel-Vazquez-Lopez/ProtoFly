# 49zzfp · When does the CB0631 contrast disappear?

## Plan before analysis

Use 49zzfo left CB0631 and all 64 matched recordings. Verify one-second signed arrival counts against 49zzfo. Score ten consecutive 100 ms bins plus the late 100–1000 ms window. Select one 100 ms bin in co by highest minimum wins across subsets, then highest smaller subset mean, then earliest bin. Freeze before testing cs. Require ≥7/8 positive paired LB3c minus LB3d contrasts with ≥3/4 per initial reward in both subsets in each cohort and positive means. Report all bins, with selection and replication separated. Check the same gates on the late window without selection.

Independently compare one-second total, both CB0573 plus right CB0542, remaining inputs, left AN_GNG_30 alone, total minus this cell and total minus all inputs of this type. Require the same gates for a positive total after subtraction and count rescued and lost comparisons. Report negative contrasts separately. Verify whether CB0631 emits any spikes. All subtraction is descriptive, preserving the original spike trains. If the total never passes, avoid interpreting restricted source groups as native transfer.

## Results · no total passed

The selected 800–900 ms window won 6/8 and 5/8 in co and 2/8 and 6/8 in cs. No window passed both cohorts. Late total wins were 7, 5, 6 and 6. The two CB0573 cells and right CB0542 together favored LB3c in all 32 comparisons. All other inputs pooled favored it in 12. CB0631 remained silent.

Subtracting left AN_GNG_30 changed 24/32 positive totals to 29/32. Subtracting both sides yielded 30/32, still only 6/8 for co B. Neither subtraction lost a positive comparison. This result cannot predict firing after a network intervention. In [earlier full-panel voltage replay](49zzda-exclusion.md), subtraction lowered control voltage without bringing LB3c close to threshold. A lesion is not justified by these numbers.

Run 49zzfp_windows.py. Bin 0 begins at contact. Rescued and lost compare each row against full one-second total. [Binned arrivals](49zzfp-replay.npz) · [All comparisons](49zzfp-summary.csv)
