# 49zu · Does an initial sensory trace follow side or identity?

## Plan before analysis

For the exact 49zt alternating schedule, compare the previously chosen KC vector to the next two initial observations before applying an outcome sign. Score whether raw cosine similarity favours the same odour on the opposite side or the different odour on the same side. Use all 220 adjacent pairs in the learning arm, counting ties separately. Call a side bias if the different odour wins ≥75% of comparisons. The schedule confounds side and identity changes, so also hold side fixed and report how often the same odour wins.

Then replace only the stored feature source. Sum baseline spike counts for each annotated olfactory ORN cell type across both sides, using all types without selecting on outcomes. This explicitly supplies an engineered way to ignore side. No current odour or reward identity enters the similarity operation. Keep the 49zt rule, arms, trajectory gates and pass criteria unchanged. Repeat the similarity checks. If this succeeds, test live sugar feedback. Do not interpret pooled sensory memory as mushroom-body plasticity.

## Results · 27 December 2026

The KC trace favoured a different odour on the same side in 179/220 comparisons (81.4%). Holding side constant gave 220/220 identity wins. Pooling 2,247 receptor cells into 53 annotated types gave 220/220 identity wins in each comparison. There were no ties. These are repeated comparisons in a counterbalanced schedule, not independent samples.

[Physical episodes](49zu-trials.csv) passed. Learning contacts out of 20 were 10, 19, 20, 19, 20, 19 then 0, 19, 20, 19, 20, 19. The frozen control matched before reversal then had no correct contacts. Never-updating gave 10, 10, 10, 9, 10, 10 then 10, 9, 10, 10, 10, 9. Each arm timed out six times. Wrong contacts were 30 learning, 127 frozen and 117 never. Both late phases reached 78/80 correct versus 39/80 without updates. Each initial assignment reached 95% or 100% in each late phase. All 20 schedules recovered by trial 9. Minimum upright was 0.905. The same 107 physical command prefixes were used. This is a one-outcome engineering rule using replayed MN9, separate odour samples and a binary task.

After 49zt, run 49zu_pool.py with prepare, simulate and report, using the body environment only for simulate.
