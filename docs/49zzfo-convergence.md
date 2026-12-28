# 49zzfo · Does the panel contrast reach silent relays?

## Plan before analysis

Use the matched 49zzfj contacts and corrected fixed graph. Primary target is CB0631, the common two-edge path to PAM11. Compare the three silent second relays from 49zzfn (CB0337, LAL119 and mALB2). Verify roots, fixed inputs and recorded output. For each target measure signed arrivals before 100 ms and one second, shifting contact spikes by 1.8 ms. Separate excitation, inhibition, total, each CB0573 side, and total after arithmetic removal of both CB0573 sources. Record the strongest positive and negative individual contributors by mean LB3c minus LB3d in co pooled over A and B, and check cs separately.

Require ≥7/8 strict paired wins with ≥3/4 per initial reward for both cohorts and subsets for each reported direction. The primary criterion is a one-second net increase at CB0631. For the other three targets require a net decrease, increase and decrease respectively for a positive downstream PAM direction (check endpoint edge signs). Treat 100 ms as secondary. Also check opposite directions. A consistent input to a silent relay motivates checking voltage or spike threshold, not claiming reward. Do not assign causal effects to arithmetic subtraction. If no target passes, locate the competing inputs and avoid gain changes.

Pre-run correction from the 49zzfn ++− routes: mALB2 inhibits PAM06, so a decrease predicts positive downstream direction.

## Results · net input criterion failed

All four cells emitted zero spikes. No total passed either direction at either duration. At one second both CB0573 inputs into CB0631 separately favored LB3c on 32/32 comparisons. Total input won 8, 4, 6 and 6 times out of eight in co A, co B, cs A and cs B. Right CB0542 was the strongest positive contributor selected in co and transferred to cs. Left AN_GNG_30 contributed −127.875 in co and −125.938 in cs on average, missing the strict transfer gate. Its edge is excitatory. More activity on LB3d reduced the difference.

At CB0337, DNge173 and right CB0248 contributed opposite signs. Left CB0480 consistently reduced input to LAL119. Left CB0177 consistently increased input to mALB2, whose output to PAM is inhibitory. These observations concern weighted arrivals only.

The first analysis stopped on a shape error when testing a single transfer cohort with a two-cohort helper. The corrected transfer test scores each cs subset separately. Run 49zzfo_convergence.py with 49zzfj contacts. [Nodes](49zzfo-nodes.csv) · [Edges](49zzfo-edges.csv) · [Replay](49zzfo-replay.npz) · [Contrasts](49zzfo-summary.csv) · [Contributors](49zzfo-leaders.csv)
