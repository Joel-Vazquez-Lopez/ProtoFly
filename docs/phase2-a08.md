# A08 · From first right spike to sustained left steering

## Plan before analysis

Trace both CB0244 cells one step upstream. Reconstruct their signed arrivals as in A07 and require exact spike agreement in each history. Report their first spike on each side and the leading positive input type at each first spike (largest relative voltage contribution, with 1e-8 mV reconstruction). Compare their total outputs and DNa02 contact counts.

For DNa02, report the first tick with cumulative left count greater than right and the first tick after which it stays greater through 10 s. Replay the full histories omitting, one type at a time, the six A06 candidates and CB0244. Also omit the six A06 types together. Keep presynaptic trains fixed. Report left and right spikes, signed clipped target sum, and the post-drive difference. Call an omission substantial only if it reduces the absolute post-drive spike gap and absolute full target sum by at least 40% on both seeds and retains ≥50% of total DNa02 output on both seeds. Rank individual types by worst-seed fractional reduction in absolute post-drive gap, even if none qualify. Follow the leading individual in a short recurrent intervention to test whether its direct contribution survives feedback. No changes to the production network.
