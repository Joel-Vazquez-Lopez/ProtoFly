# 49zzu · Can a decision ignore position and order without knowing the target?

## Plan before analysis

49zzt is underway. Only the first swapped-order score pair for one error and its match has been inspected. Unlike choosing the better orientation with access to the intended odour, averaging both orientations requires no reward label. Test three fixed transformations of the 49zzt recordings. Align raw margins to DM1 minus DM4 by presentation order only. Compare the mean across both orders at each fixed layout (two decisions per trace), the mean across both layouts at each fixed order (two per trace), and the mean of all four (one per trace). The reader only sees spike counts. Pair alignment tracks which presented channel is the same across samples. Ties are failures.

For a rule to pass, require recovery on ≥4/5 error traces and preservation of ≥4/5 successful traces. For the two-decision rules, both orientations must be correct for that trace to count. Report both scores of each orientation separately and whether both missed returns are corrected. Require both missed returns corrected to advance. No selection between rules by total after seeing results. Priority if multiple pass is reverse order, mirrored layout, then all four. An artificial reversal of the sensory layout would need an engineered transformation or a physical resampling procedure. These are selected DM1 observations from two histories with the same seed across transforms. Even a pass is a hypothesis for new data, not evidence for DM4 performance or physical navigation.

## Results

**None qualified.** Averaging all four conditions preserved five successes and recovered four errors but missed the return in history 3. That trace had a mean margin of −0.067. Selecting the best orientation with knowledge of the target would hide this failure.

| Average | Correct under each fixed setting | Errors recovered across settings | Controls retained | Returns |
|---|---|---:|---:|---:|
| Both orders | 9/10 target left, 7/10 right | 2/5 | 5/5 | 1/2 |
| Both layouts | 9/10 target first, 9/10 second | 3/5 | 5/5 | 1/2 |
| All four | 9/10 | 4/5 | 5/5 | 1/2 |

Run `.venv/bin/python experiments/05_learning/49zzu_symmetry.py` after 49zzt. [Per-trace margins](49zzu-symmetry.csv) are DM1 minus DM4. All selected traces had DM1 intended.
