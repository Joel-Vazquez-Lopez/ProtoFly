# A56 · Does the walking gate suppress usable turns?

## Plan before analysis or simulation

Reuse all 16 A55 neural histories with frozen A54 sensory steering. This is a development comparison. Separate the five known missed reversals into no walking, partial walking and continuous walking. Report DNg100 counts, maximum, windows with ≥4 spikes, raw target and signed body yaw. Check all 40 reversals against A55. If there are spikes but no 4-spike start, distinguish sparse drive from sustained subthreshold drive by counting adjacent windows both ≥2. Also compare air and strong spike rates. These measurements do not identify a cellular cause.

For each of the five missed reversals replay the exact prefix then set walking on only in that single epoch with all steering unchanged. Require exact prefix agreement within 1e−7, finite poses, sampled up ≥0.8, and unchanged filter outputs. This forced control is diagnostic only. Attribute a mechanical contribution to missing walking on a trial if it restores the correct sign by ≥0.05 rad. Require both zero-walking misses to meet that threshold for a common explanation of those two.

Separately test one hand-set causal walking rule through all 16 complete body histories. Keep the existing start at ≥4 spikes per 50 ms and stop after two successive windows below two. Also permit starting when two successive windows each have ≥2 spikes. The rule receives no cue, turn, reward or timing information. Preserve all A55 steering and mechanics. Verify the walking recurrence independently and compare paired reversals, gains, losses and pauses. At most two low-priority workers.

Require ≥12/16 full A55 physical passes, ≥35/40 correct reversals with ≥80% in each direction and ≥85% mean history accuracy, ≥15/16 correct initial turns, all upright, ≥15/16 each physical pauses, physical recoveries and timely neural restarts after confirmed stops. Require median strong forward speed ≥90% of A55 sensory. Report every miss and margins ≥0.05 rad. No retuning or default change. No claim of closed-loop navigation, learning or communication.
