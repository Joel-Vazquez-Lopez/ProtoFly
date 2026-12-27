# 49zzad · Do silent relays approach firing threshold?

## Plan before voltage recording

The 49zzac count audit found CB1308, SMPp&v1A_P03 and SMP456 silent, with a consistent net DM1 input shift only at CB1308. Reproduce the final late pair (offset +3) in each of the eight 49zzw histories, both branches. Replay both samples, 16 neural observations in total. Record v and g at every integration step after state update and before spike thresholding for the six 49zzac cells. No gain, stimulation, timing or synaptic changes. Verify whole-brain spike counts, choice scores and side estimates exactly as in 49zzz. Abort interpretation on a mismatch. Use the actual model threshold (−45 mV). All measures are specific to this simulated circuit.

For the last 900 ms of each odour sample report spike count, mean voltage, mean g, peak pre-threshold voltage, and fraction of time within 1 mV below threshold or above. Verify threshold crossings in non-refractory states against the spike count. For each of the three silent relays require zero spikes and a peak strictly below threshold on every DM1 observation. Call the relay far below threshold only if the closest observed peak is ≥1 mV below in all 16 DM1 observations. Otherwise report its smallest gap. Test whether CB1308 contains a consistent subthreshold signature of DM1 reward, requiring ≥6/8 higher mean voltages when rewarded, ≥3/4 on each side and mean increase ≥0.05 mV. Report the same contrasts on DM4 and on the two other silent relays as diagnostics. Do not equate activity in a different path with propagation along the selected path. No inference to living animals or manual threshold adjustment.

## Results

All 16 branch replays matched whole-brain counts, side estimates and choice scores at the planned tolerances. The monitor recorded 0.1 ms steps. Eligible threshold crossings reproduced the original spike counts for each of the six cells in all 32 odour samples.

**CB1308 retained a subthreshold DM1 reward effect.** The rewarded branch raised mean voltage by 0.453 mV, with 3/4 increases per side. The highest DM1 peak was −67.395 mV. Even that peak fell 22.395 mV short of firing. The effect passed the prespecified voltage criterion. It could not reach the next cell through CB1308 spikes during these samples.

| Silent relay | DM1 closest gap (mV) | DM1 mean change (mV) | Left, right increases | DM4 closest gap (mV) | DM4 mean change (mV) | Left, right increases |
|---|---:|---:|---|---:|---:|---|
| CB1308 | 22.395 | +0.453 | 3/4, 3/4 | 23.273 | +0.119 | 2/4, 3/4 |
| SMPp&v1A_P03 | 8.559 | −0.190 | 1/4, 2/4 | 9.711 | +0.383 | 2/4, 2/4 |
| SMP456 | 3.975 | +0.135 | 3/4, 2/4 | 3.903 | +0.060 | 3/4, 2/4 |

All three stayed far below threshold for both odours. None of the other five silent-cell comparisons passed the voltage consistency criterion. These are matched comparisons at offset +3 only. They leave the source of the voltage difference unresolved. The active relays PPM1201, LHCENT3 and CRE012 emitted 326, 2170 and 21 spikes across DM1 samples. See [per-sample measurements](49zzad-voltage.csv) and [summary](49zzad-summary.csv). The raw time series stay local.

After [input accounting](49zzac-input.md), use the same local setup as 49zzw.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --voltage
done
.venv/bin/python "$D/49zzad_voltage.py"
```
