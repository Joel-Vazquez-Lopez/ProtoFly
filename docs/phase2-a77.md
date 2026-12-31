# A77 · Is the index rescue local to that restart?

## Plan before analysis

Use only the two A72 development archives. Find the first selective ramp in history 657014. If it is the 1550 ms restart and the entire previous millisecond orientation, sensory, body and control trajectories agree to 1e−7, test the immediate effect before any second selective ramp. Require the guard to remain upright to +100 ms with minimum up ≥0.90, the original to cross 0.8 before +100 ms, and no other intervention difference in that interval. Otherwise classify local attribution as unresolved. Compare peak clearance only if directly available. Measure remaining and outgoing support, applied steering and lean over the first 50 ms.

On the broader panel compare only the first guarded restart per history against the corresponding A71 pause-only replay. Require exact pre-intervention matching to 1e−7, summarize the paired difference in minimum up over 100 ms and count improvements, ties (within 1e−7) and losses. Report the same summary excluding the known index history. Require positive median gain and improvement in at least two thirds of non-index pairs for a directional generalization signal. This exploratory comparison does not change A75 or train a candidate.

## Results

The local test passed. The first use of the guard in 657014 began at 1550 ms. Maximum stored prefix difference was zero. In the first 100 ms the minimum vertical up was −0.810 without the guard and 0.921 with it. Both conditions reached −0.834 applied steering at +50 ms. At +9 ms the guard had applied −0.258 and the other controller −0.833. Two remaining legs were confirmed in both. Estimated residual load on that tripod was 1.320 versus 0.781 body weights. The recorded ramp change is sufficient for a local rescue in this replay. Force changes downstream do not establish which individual leg caused it. These archives contain contact and lean data but no mesh clearances.

Two histories never invoked the guard. Among 13 other first uses, six improved minimum up, seven worsened and none tied. Median change was −0.00156. The directional generalization criterion failed. Even a striking individual rescue does not imply a reliable gain elsewhere.

[Matched prefixes](phase2-a77-pairs.csv) · [First 50 ms](phase2-a77-trace.csv) · [Analysis](../experiments/06_autonomy/local_restart.py)
