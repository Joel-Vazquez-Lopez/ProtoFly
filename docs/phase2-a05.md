# A05 · Unequal wiring or unequal firing?

## Plan before analysis

Use the A04 edges and fixed full-minute counts for both withdrawal seeds and sustained drive. Within each annotated type and sign, measure total synapse count W and synapse-weighted mean presynaptic spike count F separately for left and right targets. For groups represented on both sides, decompose the signed input gap exactly into sign × difference in W × mean F and sign × mean W × difference in F. Keep untyped and one-sided groups in a separate unresolved term. Report those three terms, both totals and by type. Require reconstruction within 1e-6 count units for each history.

Call one component dominant only if it accounts for ≥60% of the positive total gap on each withdrawal seed, exceeds either other component in absolute magnitude on each, and is positive during sustained drive. Otherwise report mixed or unresolved. This is bookkeeping on grouped inputs. Differences in weighted firing can include different mixtures of cells. No assumption of paired homologues, no circuit modification and no causal inference.
