# 49zzav · Which inputs account for the approach voltage?

## Plan before recording

Replay one approach per 49zzau history (move arm) because paired pre-taste voltages matched exactly. Use the same reset and contact path. Verify original sniff counts, choice, path, and exact final 200 ms pre-taste voltage at all nine cells. Record presynaptic spike times for all inputs and the relay voltage and synaptic state g at 0.1 ms resolution. Preserve original stimulation, thresholds and weights. Confirm the actual integration method, synaptic sign, weight, event order and delay in the running model before calculating any attribution.

Primary set is the same six silent 49zzas cells. Reconstruct the observed g and membrane voltage from the initial state and arriving events during the 200 ms approach. Include arrivals caused by earlier spikes. Use only silent non-refractory intervals for linear decomposition. Require maximum absolute reconstruction error ≤1e-6 mV, otherwise stop interpretation for that cell and report the discrepancy. Report any exclusions. Treat active left CB0546 as a descriptive comparison.

Separate initial state, positive inputs and negative inputs in the average voltage relative to rest. Report top five negative presynaptic roots per cell, their model labels, hemisphere and shares of total negative input. Require at least 4/6 reconstructed cells to have mean net input contribution ≤−2 mV in ≥7/8 histories to prioritize ongoing negative drive. Call a single root dominant only if it accounts for ≥50% of negative input in ≥7/8 histories for that relay. Otherwise report distributed input or residual initial state. No model changes or causal claims from decomposition. Use the results to decide the next matched intervention.

## Results

All nine approach cells were silent and non-refractory in all eight windows. All 72 reconstructions passed. Maximum absolute error in voltage or g was below 2 × 10⁻¹³ mV. No exclusions. The exact linear integrator used 0.1 ms steps, 20 and 5 ms time constants, rest −52 mV, and signed contact weights times 0.275 mV. Arrivals add to g after integration with 1.8 ms delay. The recorder includes the preceding state and spikes in transit.

| Relay | Initial state | Positive | Negative | Net arriving input |
|---|---:|---:|---:|---:|
| CB0032 left | −0.641 | +0.179 | −4.452 | −4.273 |
| CB0032 right | −0.625 | +1.994 | −6.469 | −4.474 |
| CB0114 left | −0.628 | +1.722 | −7.117 | −5.395 |
| CB0114 right | −1.221 | +0.153 | −7.710 | −7.558 |
| CB0272 right | −0.850 | +1.285 | −7.791 | −6.505 |
| CB0631 left | −1.175 | +4.011 | −13.700 | −9.689 |

Values are mean mV contributions relative to rest. All six met the ongoing negative drive criterion on 8/8 histories. No single root dominated any of the six. Right MBON09 …946 and …847 together contributed −5.616 mV at right CB0114, averaging 72.7% of negative drive. These are also the two largest terms in the [side comparison](49zzao-layout.md). An arithmetic contribution does not imply a change in firing. The [next test](49zzaw-release.md) examines threshold crossings. The descriptive comparison left CB0546 had one dominant source (right CB0695, 90.1% mean share) but only −0.231 mV from it.

[Per history](49zzav-balance.csv) · [Top five per relay](49zzav-sources.csv) · [Inputs with arrivals](49zzav-inputs.csv). Use the [49zzah worker commands](49zzah-reward.md) with `--balance` replacing `--reward-probe`, then `.venv/bin/python experiments/05_learning/49zzav_balance.py`.
