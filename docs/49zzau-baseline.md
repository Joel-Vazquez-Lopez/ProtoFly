# 49zzau · Is the voltage deficit already present before taste?

## Plan before pre-contact recording

49zzas retained only the final 900 ms. Repeat the 16 original contacts without changing the model. Record the nine relay voltages at 0.1 ms in the final 200 ms of approach, first 100 ms of contact and remaining 900 ms. Require identical pre-contact voltages across paired branches, exact late voltages versus 49zzas, and all 49zzas replay checks. At the six previously defined silent cells compare pre-contact mean voltage to model rest (−52 mV) and firing threshold (−45 mV). Report sugar and empty voltage changes from the paired baseline, and early versus late matched effects.

Call the deficit established before contact if mean approach voltage is at least 2 mV below rest on ≥7/8 histories and at least 75% of the pre-contact mean threshold gap remains during sugar on ≥7/8. Require ≥4/6 such cells to prioritize baseline input balance over the taste transient. Report left CB0546 as an active comparison. Rest is a model parameter. Voltage alone cannot identify inhibition or attribute the deficit to one synapse.

## Results

All 16 physical runs verified. Paired approach traces were identical and the final 900 ms matched 49zzas exactly. The first scoring attempt accessed a table property instead of the empty-contact column. The independent late-voltage check caught the mismatch. Explicit column indexing restored agreement without rerunning or changing observations.

**All six prespecified cells passed both criteria in 8/8 histories.** The approach voltage was already at least 2 mV below model rest. Percentages below are means of the within-history ratios of sustained sugar threshold gap to approach threshold gap.

| Cell | Side | Approach (mV) | Early sugar minus empty (mV) | Sustained sugar minus empty (mV) | Gap remaining |
|---|---|---:|---:|---:|---:|
| CB0272 | Right | −59.35 | +0.68 | +1.37 | 88.3% |
| CB0114 | Right | −60.78 | +0.39 | +0.58 | 94.9% |
| CB0114 | Left | −58.02 | +0.08 | +0.87 | 92.8% |
| CB0032 | Left | −56.91 | +0.71 | +1.77 | 83.2% |
| CB0032 | Right | −57.10 | +0.59 | +1.54 | 85.4% |
| CB0631 | Left | −62.86 | +1.49 | +2.62 | 86.4% |
| CB0546 (active comparison) | Left | −51.41 | +1.18 | +1.77 | 71.0% |

The active comparison began closer to threshold than any of the six silent cells. These observations prioritize measuring pre-contact input balance. They cannot establish why the baseline differs.

[Paired measurements](49zzau-pairs.csv) · [All nine cells](49zzau-summary.csv). Repeat the [49zzas procedure](49zzas-voltage.md) with `--taste-baseline` and score with `.venv/bin/python experiments/05_learning/49zzau_baseline.py`.
