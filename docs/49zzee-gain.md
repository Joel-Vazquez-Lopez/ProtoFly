# 49zzee · Is there a selective input gain for left CB0546?

## Plan before analysis

Use 49zzea native voltage and the 49zzdz measured CB0542 events. Preserve the 99.9 ms state, all other arrivals and the 1.8 ms delay. Scale the arriving pair together by 1, 2, 4, 8 and 16 from that point. Independently test right-only and left-only scaling as secondary comparisons. Require the unit response means to match the measured decomposition within 1e-6 mV and the unscaled trajectory to reproduce native voltage. Stop interpreting voltage at the first sample above −45 mV. Report first crossing times and failures per condition. This is passive replay with conditional fixed inputs.

For each of bp and bs, each original and reseeded, require ≥7/8 LB3c crossings, ≤1/8 LB3d crossings, and ≥3/4 correct for each panel by initial reward. Select the smallest passing joint gain. If no joint gain passes, inspect the side-specific cases and continuous critical gain distributions to distinguish grid spacing from overlap. If a joint gain passes, test it as a temporary diagnostic on the live model with native controls before claiming transmission. No default calibration or adoption.

## Results

Joint 8× was the only passing joint setting. It predicted first crossings for all 32 LB3c and none of the 32 LB3d contacts. The higher gain admitted false positives. Right alone at 16× passed all four sets with one false positive. Left alone never passed all sets on this grid.

| Gain | Both LB3c / LB3d | Right only | Left only |
|---|---:|---:|---:|
| 1× | 0 / 0 | 0 / 0 | 0 / 0 |
| 2× | 2 / 0 | 0 / 0 | 0 / 0 |
| 4× | 7 / 0 | 3 / 0 | 4 / 0 |
| 8× | 32 / 0 | 7 / 0 | 8 / 0 |
| 16× | 32 / 6 | 32 / 1 | 32 / 5 |

The largest seventh LB3c critical gain and smallest second LB3d critical gain were 6.1673 and 14.1499 jointly, 10.2627 and 18.2814 right alone, 10.4732 and 14.5417 left alone. Values are rounded. These conditional first crossings do not predict later spikes or PAM responses. [Live validation](49zzef-live.md)

Run 49zzee_gain.py. [Individual trials](49zzee-trials.csv) · [Gates](49zzee-summary.csv)
