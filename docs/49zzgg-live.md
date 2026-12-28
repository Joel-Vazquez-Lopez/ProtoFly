# 49zzgg · Live restriction to the 12 targets of PAM12 and PAM11

## Plan before simulation

Rerun the eight 49zzcs histories with the same schedule, seeds, empty memories, three branches, two-spike CB0573 feedback, calibrated proxy, body settings and resets. Apply the existing learned multiplier only to KC edges ending at the 12 MBONs reached by the first two 49zzgb roots. All other KC edges retain their scaled baseline. The mask is hand-set and static. No PAM spikes trigger learning. This is a matched intervention with prior knowledge of the baseline. A passing result requires independent replication and a live complementary control before claiming specificity.

Verify all 15,535 pairs and baseline weights, exact selected versus unselected multipliers every episode, and first-episode observations, MBONs, decisions and body paths against the original archives. Require all 49zzcs integrity checks and original gates: minimum upright ≥0.8, all 156 taste classifications correct including all forks, ≥20/24 acquisition, ≥7/8 final stable and ≥7/8 omission returns, ≥14/16 late per arm, ≥12/16 jointly correct late triples with ≥6/8 per initial reward and ≥1 per history. Separately require ≥15/16 late triples and no more than one lost acquisition choice against 49zzcs for retention. Report the first divergent decision, contact and taste errors. If retention fails, locate the first change in KC counts, MBON terms and score before considering a different mask. Do not tune on individual failures.

Use two low-priority workers on disjoint even and odd histories. Save each completed history atomically and reuse completed files only after checking the mask. No change to production defaults.
