# 49zzas · Where are the weak taste relays relative to threshold?

## Plan before voltage recording

Repeat all 16 fork contacts from 49zzah and record the nine 49zzar cells at every 0.1 ms integration step after integration and before thresholding. Check whole-brain sniff counts, original physical paths and choice scores to 1e-7, original contacts and MN9 counts, and exact early and late taste spike counts across the brain against 49zzah. Require eligible threshold crossings to match recorded spikes. Abort interpretation on a mismatch. Do not change stimuli, weights or thresholds.

For the last 900 ms report spike counts, mean and maximum voltage, gap to −45 mV and fraction of time at or above −46 mV. Compare sugar minus empty in each matched pair. A cell carries a consistent subthreshold signature if silent on all 16 observations, mean shift ≥0.1 mV and positive changes on ≥7/8 pairs with ≥3/4 per initial assignment. Call it far below threshold only if the closest gap is ≥1 mV. Report left CB0631 separately as the only selected CB0573 recipient. Report all nine cells by side.

Among the six silent cells with consistent net input in 49zzar require at least four consistent subthreshold signatures to prioritize investigating threshold separation. Otherwise examine input timing and inhibition. This is a diagnostic on selected paths in this model only.

## Results

All 16 physical runs reproduced, including exact early and late whole-brain contact counts. All six prespecified silent cells had a consistent sugar response below threshold, exceeding the four required. None spent any recorded time within 1 mV of firing.

| Relay | Side | Mean voltage shift (mV) | Positive pairs | Closest gap (mV) |
|---|---|---:|---:|---:|
| CB0272 | Right | +1.373 | 8/8 | 6.344 |
| CB0114 | Right | +0.578 | 8/8 | 11.257 |
| CB0114 | Left | +0.867 | 7/8 | 5.722 |
| CB0032 | Left | +1.770 | 8/8 | 5.973 |
| CB0032 | Right | +1.543 | 8/8 | 5.965 |
| CB0631 | Left | +2.617 | 8/8 | 9.033 |

The two silent cells with opposing net input showed negative shifts (right CB0546 −0.202 mV and left SLP234 −3.374 mV). Active left CB0546 gained 1.774 mV and produced ten spikes across the 16 observations. Gaps are measured over both conditions. This evidence is limited to the simulated circuit.

[All samples](49zzas-voltage.csv) · [Summary](49zzas-summary.csv). Repeat the [49zzah worker commands](49zzah-reward.md) with `--taste-voltage` replacing `--reward-probe`, then run `.venv/bin/python experiments/05_learning/49zzas_voltage.py`.
