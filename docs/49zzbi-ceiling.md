# 49zzbi · Can the observed positive events alone reach threshold?

## Plan before analysis

Use the seven 49zzbh relays and all 16 verified recordings. Compute a deliberately optimistic upper bound on voltage under any removal of negative arrivals in the late window, holding positive spike times fixed. At the initial sample replace voltage below rest by rest and negative g by zero. Keep all positive arrivals and no negative ones. The linear kernel is nonnegative, so this bounds the first crossing under the original initial state. Report the first strict crossing, or closest gap if none, and verify dominance over measured voltage at every step up to crossing within 1e-6 mV. Do not infer subsequent activity. Require replication of original peak and mean voltage within 1e-6 mV.

Prioritize inhibition only for a primary with an upper-bound crossing on ≥7/8 sugar histories including ≥3/4 per initial reward and no empty crossing. If no sugar crossing occurs, compute a second ceiling allowing all positive arrivals per cell within that window to align at the kernel maximum, adding the peak possible initial-state contribution. Report whether even this ceiling is below threshold. Distinguish insufficient total positive input from possible temporal dispersion. Timing feasibility is not implied by a loose ceiling. No live manipulation.

## Results

**Zero of 112 windows crossed with the observed positive timing.** All checks passed. Removing every late negative arrival and lifting unfavorable initial states still left left-side CB0643 at least 4.620 mV short on sugar and right-side SMP505 at least 3.897 mV short. SMP505 came closer on empty contacts (3.746 mV). Inhibition alone cannot explain silence under the fixed positive trains.

Perfect coincidence could exceed threshold in the loose bound for CB0643 (8 sugar, 0 empty), SMP505 (8 sugar, 8 empty) and left CB3199 …581 (4 sugar, 0 empty). Even that bound stayed below threshold for the other four. [49zzbj](49zzbj-trains.md) preserves within-neuron spike spacing.

[Windows](49zzbi-windows.csv). Positive gaps are shortfalls in mV. Initial and total are the favorable initial voltage contribution and summed positive kicks. Run `.venv/bin/python experiments/05_learning/49zzbi_ceiling.py` with the 49zzbh archives.
