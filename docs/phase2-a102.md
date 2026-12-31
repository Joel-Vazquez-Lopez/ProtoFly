# A102 · Is useful steering waiting behind a stop command?

## Plan and pass criteria before analysis

Reconstruct A81 memory commands for all 16 development histories. Check walking against A100, and independently integrate the cleared 100 ms steering filter every 0.1 ms. Check its endpoint on walking windows against applied steering within 1e−8. Require exact walking counts per reversal, and positive walking endpoint sums on 117/135 as in A81. Stop interpretation on mismatch.

For every 50 ms window record requested-side filtered steering at the end of the window, including stops when the gait does not use it. Distinguish upstream walking off (including overlaps with the contrast block), contrast block alone, and walking. Split positive and negative endpoint sums by state. Count misses with at least two stopped windows with signed endpoint ≥0.1 in the same state, regardless of adjacency. Separately count consecutive pairs. A source qualifies for a focused experiment if it covers ≥8/20 misses, ≥3 per side and ≥5 histories, with ≥5 misses having consecutive pairs. Report how often this happens on correct reversals too.

For each qualifying source also test a diagnostic upper bound on sign gains by adding only its positive stopped endpoints to the signed walking sum. Require ≥5 missed turns crossing from nonpositive to positive, including both sides. A direction-aware upper bound uses the answer and is never a controller. This only tests availability of steering, not whether walking would physically help. No A74 use, changes to defaults or independent validation claims.
