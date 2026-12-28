# 49zzcz · Timed input to silent CB0631

## Plan before recording

Repeat all 32 matched subtype contacts from 49zzcy with unchanged circuitry. Record left CB0631 voltage and g from 99.9 ms to the end of contact at 0.1 ms resolution after group integration. Collect every incoming spike affecting the late samples using live edge weights and the verified 1.8 ms delay. Require exact earlier approach checks, original whole-neuron early and late spike counts and 49zzcy voltages, no refractory samples, and reconstruction of voltage and g to 1e-6 mV. Do not select or drop windows.

Decompose mean late voltage relative to rest into starting state, left and right CB0573, left AN_GNG_30 root 720575940655014049, the two leading LHCENT1 roots from 49zzcx and remaining input. Verify additivity to 1e-6 mV. For each cohort compare paired LB3c minus LB3d mean contributions. Require the detector pair alone and then the detector pair plus AN_GNG_30 to gain ≥0.1 mV on average, positive in ≥7/8 histories and ≥3/4 per initial reward separately. Also report full mean response and median first effective arrival by panel for named sources, excluding absent events and reporting missing counts. If the detector pair passes but the combined group fails, prioritize matched fixed-input removal of AN_GNG_30 before considering any graph edits. Otherwise examine remaining inhibition. Passive decomposition cannot establish changes in network behaviour.

## Results

All 32 approaches, counts and voltage traces verified. Maximum reconstruction error was 1.57 × 10⁻¹³ mV or less. The mean contributions of left and right CB0573 were consistently larger on LB3c. Left AN_GNG_30 provided positive arrivals only on LB3d. Including that source eliminated the reliable contrast in the three-source sum.

| Cohort | Left / right CB0573 gain (mV) | Pair | AN_GNG_30 | Combined | Full |
|---|---:|---:|---:|---:|---:|
| bp | +0.231 / +0.220 | +0.452 (8/8) | −0.441 | +0.011 (4/8) | +0.193 (6/8) |
| bs | +0.213 / +0.204 | +0.417 (8/8) | −0.591 | −0.174 (0/8) | +0.182 (6/8) |

Median first effective arrivals in ms from contact onset within the late analysis, with number absent out of eight in parentheses. Arrivals refer to the synaptic update preceding integration by 0.1 ms.

| Cohort and panel | CB left | CB right | AN | LHCENT1 left | LHCENT1 right |
|---|---:|---:|---:|---:|---:|
| bp LB3c | 109.70 (0) | 115.75 (0) | none (8) | 105.45 (0) | 103.40 (0) |
| bp LB3d | 717 (7) | 344.80 (7) | 184.80 (0) | 107.30 (0) | 104.30 (0) |
| bs LB3c | 111.75 (0) | 126.70 (0) | none (8) | 106.00 (0) | 103.35 (0) |
| bs LB3d | none (8) | none (8) | 145.25 (0) | 106.85 (0) | 106.05 (0) |

Run the 49zzcy commands with `--relay-timing` replacing `--relay-voltage`, then `.venv/bin/python experiments/05_learning/49zzcz_timing.py`. The [replay](49zzcz-replay.npz) follows 49zzcy window order. Its initial sample is at 99.9 ms. [Windows](49zzcz-windows.csv) · [Contributions](49zzcz-summary.csv) · [Exclusion](49zzda-exclusion.md)
