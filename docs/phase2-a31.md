# A31 · Late restart after confirmed stopping

## Plan before analysis

Repeat A30 but begin both interventions only at the start of the final second (4 s), keeping both histories intact through weak odour. Require exact pre-intervention ticks, no walking command for the final ten pre-intervention windows, and zero recorded DNg100 replay input throughout. Compare the same four conditions with live bilateral feedback. For a restart require walking by window four, ≥16 of 20 final walking windows and ≥70% pre-odour spikes on both seeds. This remains a mechanistic counterfactual. No substitution of stored spikes in the production simulator.

## Results

All prefix and stopped-state checks passed. Removing only inhibition gave 10 and 9 walking windows. Restoring only DNbe003 gave two spikes and no walking on each history. Combined intervention reactivated walking by the first and second windows (50 and 100 ms), with 94 and 69 spikes and 20 and 17 active windows. This identifies a sufficient combination in the isolated recurrent pair. It requires artificial input substitution and disconnection, so autonomous recovery in the intact model remains untested by this intervention.

[Four conditions per history](phase2-a31-summary.csv)
