# 49i · Can the model carry a signal to the descending neurons?

## Plan and decision rule · written before analysis

Use the same 13 PAM-associated MBON types as [49h](learning.md), selected by at least 100 incoming PAM synapses per type. Trace each cell separately to each DNa02 and DNg100 cell. Use the same brain graph as 49h, without the body experiment's diagnostic lesion. Sum synapses by directed pair. Compare recorded edges with edges retained after dropping zero transmitter signs in the model. The hand-set ×5 gain and selective deletion in 49h affect Kenyon cell inputs, so also check whether any shortest model route requires a Kenyon cell as a relay.

For each target report counts of sources by minimum hop distance, including unreachable sources. A target passes structural reachability if any source reaches it in the model. Call a route short at three edges or fewer (a descriptive cutoff). For each target show a shortest route maximising the weakest synapse count among equally short routes, with model signs. Repeat reachability with at least 10 synapses per edge as a hand-set sensitivity check.

If all targets pass via short routes independent of Kenyon cells, reject a complete wiring gap and prioritise a trial-level activity audit. If any fail, check missing labels or longer routes first. Connectivity cannot establish whether the MBONs that changed fired along these paths, whether opposing inputs cancelled or whether left and right changed differently.
