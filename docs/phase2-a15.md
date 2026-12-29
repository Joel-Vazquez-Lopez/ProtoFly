# A15 · Does CB0564 sustain the left bias?

## Plan before simulation

Use both A09 matched histories. Run 500 ms of intact stimulation, save the whole network at withdrawal and branch without resetting its activity. Compare intact, zeroing only the bilateral CB0564 → DNa02 edges, only CB0564 → DNg75, and both routes together for the next 500 ms. Require exactly two inhibitory edges per route with the A04 and A13 identities and weights, no other weight changes, identical A09 monitored prefix and an exact intact A09 continuation. Use two low-priority workers at most. No sensory input after withdrawal. These are transient causal diagnostics.

Report left/right DNa02 and DNg75, DNg100 totals, signed clipped target sums and interaction (both minus direct minus upstream plus intact for the signed DNa02 gap). Call a route contributory if its removal reduces the absolute DNa02 gap by ≥15% on both seeds. Require ≥50% reduction in both absolute spike gap and absolute clipped target sum with ≥70% retained DNa02 and DNg100 totals on both histories to call an intervention sufficient here. Report opposite signs explicitly. No production changes. If insufficient, look for a common sustained activity pattern across the six A08 pathways. Require separate left and right odour testing for any proposed correction.

## Results

All integrity checks passed. Direct removal reduced the gap by 36.0% and 23.9%, passing the contribution rule. Upstream removal restored right DNg75 from zero to 11 and 18 spikes, but the steering gap dropped by only 2.0% and 30.4%. Both routes together reduced it by 32.0% and 43.5%. Interaction was +3 and +5 spikes. All steering sums stayed positive. Combined target reduction was only 22.4% and 20.0%. No intervention met sufficiency. A smaller neural gap can still saturate the clipped turn command.

[Measurements](phase2-a15-summary.csv)
