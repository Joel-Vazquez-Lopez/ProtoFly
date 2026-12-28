# 49zzes · Does the transfer difference survive matched active counts?

## Plan before analysis

Use 49zzer distance one and two, removing CB0573 and restricting both to roots active in any delayed bin. Reproduce the archived integer Gram matrices. Keep all 233 active direct sources. Draw 256 subsets of 233 distinct active distance-two sources from the 3,304 in ascending root order using NumPy default_rng(490519), one draw at a time without replacement within draws. Do not select or optimize subsets. Score the same held-out paired differences and four directional gates as 49zzer. Report the fraction meeting all four gates and the median worst-set strict wins. Require ≥75% of draws to pass and median worst ≥7 for broad count-matched transfer. These overlapping draws are a sensitivity analysis, not new independent observations.

Separately remove the 52 responsive late sources identified in 49zzer and score the remaining full active distance-two population against the original four gates and a single-group exact one-sided paired sign reference at 0.05. Repeat on the 52 alone descriptively. Their selection uses the same histories, so neither subset is independent evidence. Identify which immediate predecessors of PAM receive these 52 inputs, including target side, late silence, any delayed activity, predicted sign and reliable net direction from 49zzeb. Identify overlap with the 233 active direct roots. Reconcile all two-edge paths. If transfer depends on a small responsive subset, prioritize where those inputs fail to drive direct sources. If broad transfer survives, distinguish projection sign cancellation from loss at spike threshold.

## Results

223 of 256 draws (87.1%) met all four transfer gates. Median worst-set performance was 8/8. Both prespecified criteria passed. Only two draws contained none of the 52 responsive cells and both failed. The complete remaining population nevertheless reached 8, 7, 7 and 7 strict wins with cosine 0.157 and p = 0.000031. The 52 alone reached 8/8 throughout with cosine 0.984 and p = 0.000031. Selection used these same histories. Subsets overlap heavily.

The first path check stopped before scoring because the detector-excluded paths numbered 340 while the archive included 342. Restoring the two CB0573 paths for the integrity check reproduced all 342 exactly. They were then excluded as planned. Of the 340 remaining paths, 218 traversed silent intermediates and 122 active ones. Only three active paths had aligned net drive. They converged on right SAD084 and predicted a decrease at left PAM07. No direct source passed the late spike gate. Active direct relays comprised five left and sixteen right cells.

Run 49zzes_matched.py. [Paired inputs](49zzes-replay.npz) · [Draws](49zzes-draws.csv) · [Paths](49zzes-paths.csv) · [Results](49zzes-summary.csv) · [Weighted projection](49zzet-projection.md)
