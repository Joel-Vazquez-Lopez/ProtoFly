# 49k · Does the sensory sample favour one side?

## Plan and pass criteria, written before checking the inputs

49j showed a right-heavy MBON loss. Before interpreting the asymmetry, audit 49h's hand-set choice of the first 38 annotated bilateral olfactory neurons per odour sorted by root ID. Compare left and right counts against all eligible cells by odour, then compare the summed absolute nonzero outgoing model weights of those selected sensory neurons by source side. The latter is a structural proxy only. Report target MBON baseline and post-deletion spikes by side for both odours and the fractional loss on each side.

Call the input sample balanced only if each side supplies 40–60% of cells and 40–60% of outgoing absolute weight for both odours. Flag a side difference in fractional DM1 loss if the absolute gap is at least 10 percentage points using pooled A and B counts. These are descriptive thresholds set by hand. If sampling fails, prioritise a balanced input replication. Otherwise check stability across seeds before interpreting a sided effect. No new simulation or parameter fitting.
