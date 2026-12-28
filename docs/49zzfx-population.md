# 49zzfx · Can population peaks distinguish individual contacts?

## Plan before analysis

Use the 377 cells fixed by 49zzfu. Compute the same one-second passive peaks on the original bp and bs contacts from 49zzfd, excluding reseeded duplicates. Fit a nearest-centroid rule on those 16 full-panel pairs only. Use Euclidean distance on unscaled signed peaks as primary, positive-only peaks as diagnostic and the two CB0573 one-second spike counts as control. Report the frozen bilateral two-spike late control too. Score individual contacts in co and cs across subset A, subset B, full panels and omission. A tie fails either class. Require ≥7/8 correct with ≥3/4 per initial reward for every condition and cohort including omission. Require a working control for interpretation. Verify the matched peaks against 49zzfv and source counts against archived subset data.

These are retrospective transfers. The feature set was chosen using absence of actual spikes in the scoring histories. A passing result requires independent replication and would not show the silent cells transmit the information. On failure identify full versus subset losses and whether paired margins still favor LB3c. No refitting or threshold search on the scoring histories.

## Results · population rules failed, late control passed

| Rule | LB3c hits / 48 | Correct controls / 64 | Passing groups / 14 |
|---|---:|---:|---:|
| Signed peak centroid | 12 | 58 | 8 |
| Positive peak centroid | 21 | 46 | 1 |
| CB0573 count centroid | 24 | 64 | 10 |
| Late bilateral two-spike rule | 47 | 64 | 14 |

There were no ties. The signed rule detected 5/16 full, 4/16 A and 3/16 B contacts. Its paired margin favored LB3c in 14/16 full, 12/16 A and 10/16 B comparisons. The count centroid detected every full LB3c contact and missed every B contact even though it ranked all pairs correctly. The fixed late rule missed one co B contact. The two rules use different windows and thresholds.

This rules out the tested population readout as a reliable substitute on these histories. No circuit, learner or behavior was changed. Before more readout searches, audit how the simulated reward population and its connections correspond to the actual learning rule, including which cells could deliver a compartment-specific signal. A generic PAM response alone would not demonstrate that connection.

Run 49zzfx_population.py. Replaying 49zzfv recomputes the scoring peaks. The additional replay stores original training events and control counts. [Replay](49zzfx-replay.npz) · [Scores](49zzfx-scores.csv) · [Gates](49zzfx-summary.csv)
