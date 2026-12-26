# 49z cell audit · Which targets express the change?

## Plan before examining held-out MBON output

Report the eligibility and held-out activations of each target in [49z](49z-context.md). Group each target's change by whether its incoming KC pattern enabled the gate. Pool baseline and conditional MBON counts over all 12 held-out trials per odour. Use the same target IDs, no new fitting. Independently check the vectorised eligibility and activation calculations against direct distances to the two training means. Verify all 924 balanced schedules and both fixed assignments. Require exact agreement on all binary decisions.

For each assignment reconcile the two groups' signed losses to the total and flag the eligible group as dominant if it accounts for more than half of a positive total loss. Check that trials with no change to any weight have identical full neuron counts and motor windows to baseline. If there is a discrepancy, suspend interpretation and investigate. Eligibility alone cannot establish causal attribution in the recurrent model. Preserve the originally specified protected-cell ablation criterion.
