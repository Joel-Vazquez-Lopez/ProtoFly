# 49zzgc · Why are the two high-coverage PAM cells silent?

## Plan before analysis

Freeze the first two 49zzgb roots, right PAM12 and left PAM11. Verify zero excitatory arrivals and output across all 112 contacts. List every positive input separately with its edge weight, observed activity and 49zzfv replay eligibility. Include excluded cells in coverage but label unavailable peaks. For eligible inputs measure peak advantages (LB3c minus LB3d by subset and full, full LB3c minus omission) in positive-only and signed replay. Require ≥7/8 strict wins with ≥3/4 per initial reward and positive mean in every cohort and condition for a consistent contrast. Test decreases symmetrically. Report the maximum signed peak and number of possible positive-only crossings. No threshold tuning.

Estimate the peak from a single synchronous volley of all positive inputs from rest using the 49zzfs discrete filter, then calculate the minimum number of identical volleys separated by 2 ms needed to exceed 7 mV within one second. Treat this as a hypothetical excitation bound, with no assertion of attainable firing rates. Report how many spikes are needed from the strongest single source under the same protocol. No network edits. If neither candidate has consistent upstream contrast, distinguish whether sources with reliable taste spikes elsewhere in the graph even reach these terminals through additional steps.

## Results · no effective excitation

Both targets had zero positive arrivals and zero spikes. All 15 incoming positive connections originated in silent cells. Both DPM cells project to both targets and a separate PAM11 projects to left PAM11. These five connections had no 49zzfv peak estimates. None of the ten remaining sources passed a peak contrast in either direction. CRE071, the sole eligible right PAM12 input, peaked at +1.392 mV signed. Four left PAM11 inputs crossed in excitation-only replay. None crossed with inhibition.

| Target | Inputs | Single volley above rest | Volleys needed | Strongest input alone |
|---|---:|---:|---:|---:|
| Right PAM12 | 3 | 1.213 mV | 7 | 29 spikes |
| Left PAM11 | 12 | 4.591 mV | 2 | 8 spikes |

These bounds use synchronous repetition every 2 ms, rest, no inhibition and a fixed passive filter. No such input was observed. Run 49zzgc_bottleneck.py. [Inputs](49zzgc-inputs.csv) · [Bounds](49zzgc-volley.csv)
