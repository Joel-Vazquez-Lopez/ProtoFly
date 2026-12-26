# 49n · Express reward-dependent weights in the whole brain

## Plan before running

Apply the 49m rule without tuning. Use the same 12 recorded training presentations from intact condition A (49103–8, both odours). Give the local update binary KC activity and a direct reward or omission signal, then express the resulting depression once at existing KC → target MBON connections. Compare DM1 rewarded, DM4 rewarded and alternating reward. No deleted synapses, no externally computed odour-specific mask, no simulated dopamine or online feedback during training. Hand-set choices are those in [49m](49m-memory.md), including scale ×5, gain 3 and delayed expression.

Verify baseline seed 49103 DM1 exactly against saved whole-brain counts in each run. Measure the six held-out paired seeds 49109–14 in both odours with frozen weights. Use the identical baseline trials of 49l. These seeds were held out of learning but also used for the 49m proxy, so this is a mechanistic follow-up on the same split. An independent replication would still be needed.

For each reward assignment require pooled target MBON spikes to fall ≥30% to the rewarded odour, change by <10% in absolute magnitude to the other odour and decrease on at least 5/6 rewarded pairs. Require absolute changes below 10% for both odours in the alternating control. Both assignments and control must pass for bidirectional specificity. Report steering and walking by side descriptively. A pass here cannot validate navigation. On failure compare KC input removal with the earlier deletion and localise the shortfall before choosing another rule.
