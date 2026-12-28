# 49zzfn · Bilateral CB0573 routes to PAM

## Plan before analysis

Enumerate simple paths of one to three nonzero fixed edges from either CB0573 to the 307 PAM endpoints. Exclude both sources, stimulated receptors and PAM cells as intermediates. Use the same 64 matched subset contacts as 49zzfm. Verify bilateral source counts against 49zzff. Report path counts and distinct targets by source, target side, depth and edge signs.

For positive paths repeat the 49zzfm ordered spike gate, requiring gaps strictly greater than 1.8 ms and zero LB3d chains. For all paths, test the cumulative sign at each stage using one-second LB3c minus LB3d spike counts paired within history. Require strict agreement in ≥7/8 and ≥3/4 per initial reward in each cohort and subset, including the source. Report the first failing stage. Require a positive final sign and all stages passing to nominate a reward candidate. Positive-only routes additionally require the ordered gate. A decrease requires measurable control firing. Neither sign agreement nor ordering proves causation.

If no path passes, measure the furthest reliable stage and whether the next cells are silent on both panels. Prioritize a contrast at the first failing relay over another hand-set gain.

## Results · no route passed

Left CB0573 reached 96 PAM cells through 432 structural routes and right CB0573 reached 70 through 271 routes, with 102 distinct endpoints overall. Neither source had a direct edge. Each had one two-edge route through left CB0631 to left PAM11. None of the 308 positive-only paths completed even one ordered LB3c chain.

Both sources passed the count criterion. On the left, 428 paths failed at the first relay (324 silent) and four at the second. On the right, 266 failed at the first relay (220 silent) and five at the second. All nine second-stage failures were silent at that stage, involving CB0337, LAL119 and mALB2. Silence prevents detecting disinhibition through a decrease in firing. Shared cells mean path counts are not independent replications.

Run 49zzfn_signed.py with 49zzfj contacts. The fail column uses 0 for source, 1 for first relay and so on. The chains column uses −1 for routes with inhibition. [Nodes](49zzfn-nodes.csv) · [Edges](49zzfn-edges.csv) · [Replay](49zzfn-replay.npz) · [Paths](49zzfn-paths.csv) · [Summary](49zzfn-summary.csv)
