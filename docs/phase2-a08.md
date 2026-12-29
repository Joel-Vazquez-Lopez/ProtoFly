# A08 · From first right spike to sustained left steering

## Plan before analysis

Trace both CB0244 cells one step upstream. Reconstruct their signed arrivals as in A07 and require exact spike agreement in each history. Report their first spike on each side and the leading positive input type at each first spike (largest relative voltage contribution, with 1e-8 mV reconstruction). Compare their total outputs and DNa02 contact counts.

For DNa02, report the first tick with cumulative left count greater than right and the first tick after which it stays greater through 10 s. Replay the full histories omitting, one type at a time, the six A06 candidates and CB0244. Also omit the six A06 types together. Keep presynaptic trains fixed. Report left and right spikes, signed clipped target sum, and the post-drive difference. Call an omission substantial only if it reduces the absolute post-drive spike gap and absolute full target sum by at least 40% on both seeds and retains ≥50% of total DNa02 output on both seeds. Rank individual types by worst-seed fractional reduction in absolute post-drive gap, even if none qualify. Follow the leading individual in a short recurrent intervention to test whether its direct contribution survives feedback. No changes to the production network.

## Results

CB0244 replay matched all ticks. CB0409 supplied the largest positive contribution at all four first spikes (6.84–7.06 mV). CB0244 fired less often on the left (239 vs 292 and 222 vs 302), but had 13 vs 5 contacts onto DNa02. Removing its direct input barely affected the long-run gap.

Cumulative DNa02 counts first favoured left at 78.3 and 37.1 ms, then remained ahead from 78.3 and 55.0 ms through 10 s. No individual passed. CB0564 led by worst-seed post-drive reduction (22.9%), just ahead of LAL051 (22.7%).

Removing all six direct input types together passed on both histories. Post-drive left minus right went from +384 and +403 to −10 and −7 spikes. Clipped target sums went from +172.6 and +186.2 to −12.4 and −5.8. Total output retention was 95.3% and 95.0%. This overshot slightly to the right in a fixed-input replay. Normal sensory steering was not tested.

[All removals](phase2-a08-summary.csv) · [CB0244 inputs](phase2-a08-trace.csv) · [Worst-seed scores](phase2-a08-rank.csv)
