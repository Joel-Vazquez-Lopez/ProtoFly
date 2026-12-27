# 49zzav · Which inputs account for the approach voltage?

## Plan before recording

Replay one approach per 49zzau history (move arm) because paired pre-taste voltages matched exactly. Use the same reset and contact path. Verify original sniff counts, choice, path, and exact final 200 ms pre-taste voltage at all nine cells. Record presynaptic spike times for all inputs and the relay voltage and synaptic state g at 0.1 ms resolution. Preserve original stimulation, thresholds and weights. Confirm the actual integration method, synaptic sign, weight, event order and delay in the running model before calculating any attribution.

Primary set is the same six silent 49zzas cells. Reconstruct the observed g and membrane voltage from the initial state and arriving events during the 200 ms approach. Include arrivals caused by earlier spikes. Use only silent non-refractory intervals for linear decomposition. Require maximum absolute reconstruction error ≤1e-6 mV, otherwise stop interpretation for that cell and report the discrepancy. Report any exclusions. Treat active left CB0546 as a descriptive comparison.

Separate initial state, positive inputs and negative inputs in the average voltage relative to rest. Report top five negative presynaptic roots per cell, their model labels, hemisphere and shares of total negative input. Require at least 4/6 reconstructed cells to have mean net input contribution ≤−2 mV in ≥7/8 histories to prioritize ongoing negative drive. Call a single root dominant only if it accounts for ≥50% of negative input in ≥7/8 histories for that relay. Otherwise report distributed input or residual initial state. No model changes or causal claims from decomposition. Use the results to decide the next matched intervention.
