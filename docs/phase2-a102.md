# A102 · Is useful steering waiting behind a stop command?

## Plan and pass criteria before analysis

Reconstruct A81 memory commands for all 16 development histories. Check walking against A100, and independently integrate the cleared 100 ms steering filter every 0.1 ms. Check its endpoint on walking windows against applied steering within 1e−8. Require exact walking counts per reversal, and positive walking endpoint sums on 117/135 as in A81. Stop interpretation on mismatch.

For every 50 ms window record requested-side filtered steering at the end of the window, including stops when the gait does not use it. Distinguish upstream walking off (including overlaps with the contrast block), contrast block alone, and walking. Split positive and negative endpoint sums by state. Count misses with at least two stopped windows with signed endpoint ≥0.1 in the same state, regardless of adjacency. Separately count consecutive pairs. A source qualifies for a focused experiment if it covers ≥8/20 misses, ≥3 per side and ≥5 histories, with ≥5 misses having consecutive pairs. Report how often this happens on correct reversals too.

For each qualifying source also test a diagnostic upper bound on sign gains by adding only its positive stopped endpoints to the signed walking sum. Require ≥5 missed turns crossing from nonpositive to positive, including both sides. A direction-aware upper bound uses the answer and is never a controller. This only tests availability of steering, not whether walking would physically help. No A74 use, changes to defaults or independent validation claims.

## Results

All walking counts and filter checks passed, including 117 positive walking sums. Of 116 stopped windows on missed turns, 113 had the upstream walking decoder off (two also had the contrast block). Only three were stopped by contrast alone. The upstream decision uses recent bilateral DNg100 counts through the hand-set [sustained walking rule](../experiments/06_autonomy/coordination.py).

| Stop source | Misses with useful steering | Left / right | Histories | Consecutive pairs on misses | Correct turns with pairs |
|---|---:|---:|---:|---:|---:|
| Upstream off | 14/20 | 7 / 7 | 10 | 14 | 58/115 |
| Contrast alone | 1/20 | 1 / 0 | 1 | 1 | 0/115 |

Counts in the last two columns are turns containing a pair. All qualifying turns contained consecutive windows. Upstream availability passed, but even crediting every favourable stopped endpoint changed only four missed command sums to positive, all right. Contrast alone changed zero. **Neither source passed both criteria.** These hypothetical sign changes do not count as rescued physical turns.

In a descriptive split, 11/12 missed left turns already had a positive signed steering sum while walking. Only 1/8 missed right turns did. Endpoint sums omit the within-window ramp and gait dynamics. A positive sum can coexist with a wrong physical turn. The next comparison should measure the actual steering sent through the ramp and the heading change during walking and stops separately, then test whether the timing of usable steering differs by side. Keep natural pauses intact.

[Windows](phase2-a102-windows.csv) · [Turns](phase2-a102-turns.csv) · [Criteria](phase2-a102-gates.csv) · [Run stop_steering.py](../experiments/06_autonomy/stop_steering.py) with PYTHONPATH=src using the A57 inputs and A100 archive. The [reconstruction tests](../experiments/06_autonomy/yaw_torque_checks.py) cover A100–A102.
