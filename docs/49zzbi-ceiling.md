# 49zzbi · Can the observed positive events alone reach threshold?

## Plan before analysis

Use the seven 49zzbh relays and all 16 verified recordings. Compute a deliberately optimistic upper bound on voltage under any removal of negative arrivals in the late window, holding positive spike times fixed. At the initial sample replace voltage below rest by rest and negative g by zero. Keep all positive arrivals and no negative ones. The linear kernel is nonnegative, so this bounds the first crossing under the original initial state. Report the first strict crossing, or closest gap if none, and verify dominance over measured voltage at every step up to crossing within 1e-6 mV. Do not infer subsequent activity. Require replication of original peak and mean voltage within 1e-6 mV.

Prioritize inhibition only for a primary with an upper-bound crossing on ≥7/8 sugar histories including ≥3/4 per initial reward and no empty crossing. If no sugar crossing occurs, compute a second ceiling allowing all positive arrivals per cell within that window to align at the kernel maximum, adding the peak possible initial-state contribution. Report whether even this ceiling is below threshold. Distinguish insufficient total positive input from possible temporal dispersion. Timing feasibility is not implied by a loose ceiling. No live manipulation.
