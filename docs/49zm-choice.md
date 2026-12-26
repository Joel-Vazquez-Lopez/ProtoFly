# 49zm · Which patch does the body reach first?

## Plan before two-source trials

Keep 49zl geometry, continuous movement, 100 ms updates, 50 ms contact checks, sensory bins, 2.4 s limit, 5 mm patches and the frozen mixed model. Put one odour on each side simultaneously. Swap positions and reward independently. Treat each source as a separate sequential sniff within the same controller update, alternating presentation order by seed and step. This assumes perfect separation of odour channels, not a simultaneous neural mixture. Both sniffs use the same pose. For each, the current body pose selects the neural sample. Choose the higher predicted match score, breaking exact ties by presentation order. Apply its side, walking input and 49zi gain. The motor rule sees two neural observations with no channel labels or positions.

For a reward-blind preference control, replace both observations with their baseline neural records, still selecting the higher score, with gain fixed high to preserve movement. Also freeze the initial samples for an open-loop control retaining reward. Stop on first entry to either patch. Score misses as failures. For each of the four odour × initial side combinations require ≥8/10 correct first contacts, ≤1/10 wrong contacts, ≥0.8 upright throughout and a sensory change before every correct hit. Within each layout require ≥8/10 pairs switching first contact correctly when assignment changes, with both layouts switching for ≥8/10 seed pairs. Require a ≥30 percentage point overall advantage over each control. Verify that blind histories are identical under both assignment labels. Report timeouts separately. Thresholds, sampling sequence, winner selection and gains are engineered.

First use development banks, then run unchanged on the reserved fresh banks if development passes. Fresh evidence requires the single-source physical and neural gates too. These are separate assignments under frozen memories. They do not demonstrate online acquisition or reversal learning. This engineering assay leaves the full biological choice milestone open.

## Development outcome

[All 40 live trials](49zm-dev.csv) made the correct first contact with a median time of 1.425 s of simulated motion. Blind trials had 11 correct contacts, 11 wrong contacts and 18 timeouts, exactly balanced on contact because trajectories were identical across reward labels. Frozen trials all timed out. Both layouts switched correctly for all ten seeds. Minimum upright score was 0.907. There were 279 unique command prefixes. Repeat unchanged on the reserved response banks.
