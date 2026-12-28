# 49zzcl · Which spike counts carry the second update?

## Plan before analysis

Use the audited 49zzck decay and both conditions for all eight matched seeds. Rebuild the target-minus-alternative margin per feature from observed counts and the unchanged 49zzcg coefficients. Subtract decay from both. Require all margins and summed changes to match within 1e-7. Group by MBON side and cell type, with KC totals separate by side. Export all features and sort by mean signed gain. Report both initial reward directions separately.

For each group separately remove its change from the full margin and add its change alone to the decay margin. Count strictly positive margins and ties separately. Call a group necessary for this score shift if removing its change leaves at most 1/8 correct, and sufficient if adding its change alone gives at least 7/8 correct. Require at least three losses or rescues per initial odour respectively. Report joint MBON and joint KC totals too. This is additive score attribution, with no neural disconnection or retraining. If distributed, retain the full reader for further tests. If concentrated, test transfer of that attribution before proposing a smaller reader.

## Results

All reconstructed margins passed. The mean gain was +0.12226. Bilateral MBON changes cleared the sufficiency gate with 7/8 rescues (3/4 DM1, 4/4 DM4). Removing those changes left two successes, missing the necessity gate. No individual type cleared either gate. Retain the full reader.

| Change | Mean gain for initial DM1 | Mean gain for initial DM4 | Correct without change | Correct with only this change |
|---|---:|---:|---:|---:|
| Right MBONs | +0.07679 | +0.15190 | 3/8 | 5/8 |
| Left MBONs | +0.01502 | +0.01603 | 8/8 | 1/8 |
| Right MBON07 subset | +0.07723 | +0.10635 | 3/8 | 6/8 |
| Both KC totals | +0.02051 | −0.03575 | 7/8 | 2/8 |

Right MBON07 accounted for about 75% of the mean net gain. Its two roots contributed +0.06365 and +0.02814. The rows overlap. These are changes to a linear decision score, not a neural lesion. No ties occurred.

Run `.venv/bin/python experiments/05_learning/49zzcl_contributions.py`. In the [summary](49zzcl-summary.csv), initial −1 combines rewards, 0 denotes DM1 and 1 denotes DM4. [All 256 feature changes](49zzcl-features.csv) · [Omission tradeoff](49zzcm-omission.md)
