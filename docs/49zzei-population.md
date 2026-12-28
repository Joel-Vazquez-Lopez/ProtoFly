# 49zzei · Is the excitation deficit widespread?

## Plan before analysis

Extend the rest-state positive-only control to all 307 PAM targets and all 64 intact contacts. Use every positive 49zzeb input. Reconcile late source counts, identities, and the six 49zzeh peak gaps to 1e-6 mV. Include delayed arrivals from 99.9 ms to the last effective tick. Start with zero synaptic state at rest. Ignore inhibition and feedback. Interpret a peak above threshold only as a first crossing. Use actual late endpoint spikes as a separate outcome.

For each side count targets without positive edges, with no positive LB3c arrivals, with at least one potential LB3c crossing, with ≥7/8 LB3c crossings and ≥3/4 per initial reward in all sets, and with that reliability plus ≤1/8 LB3d crossings and ≥3/4 correct per initial reward in all sets. Report actual recruitment and nonselective crossings separately. Also require ≥0.1 mV mean LB3c peak advantage, ≥7/8 strict wins and ≥3/4 per initial reward in each set to prioritize subthreshold signals among cells with no crossings on either panel. Rank passing subthreshold cells by smallest worst-set median LB3c gap then ID. If none pass, compare panel-independent recruitment capacity with reliable input pathways before choosing another relay. No changes to the learner.

## Results

Only 11 of 307 targets had even one predicted LB3c crossing from recorded positive arrivals alone. All nine with reliable LB3c crossings also crossed reliably on LB3d. No endpoint passed the selective crossing criterion, the actual selective firing criterion or the subthreshold peak criterion. The six reference gaps matched within tolerance.

| Side | Cells | No positive edges | No LB3c arrivals | Any LB3c crossing | Reliable on both panels | Actual LB3c firing |
|---|---:|---:|---:|---:|---:|---:|
| Left | 154 | 15 | 66 | 4 | 3 | 3 |
| Right | 153 | 11 | 69 | 7 | 6 | 5 |

This is a fixed-input calculation from rest. It omits earlier state, inhibitory drive, resets and feedback. Peaks past threshold only establish that a first crossing occurred. Right PAM05 720575940626135122 was the one reliable positive-only target without actual LB3c spikes. [Pathway overlap](49zzej-overlap.md) examines this exception.

Run 49zzei_population.py. [Arrival replay](49zzei-replay.npz) · [All endpoints](49zzei-summary.csv)
