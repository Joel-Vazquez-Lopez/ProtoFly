# 49zzbh · Does positive drive bring silent relays close to firing?

## Plan before recording

Primary cells per 49zzbg are left CB0643 and right SMP505. Include the other five passing cells as exploratory comparisons. Replay all 16 original 49zzah trials with the model unchanged and the same trajectory, contact, score, whole-brain spike, weight, timestamp and delay checks as 49zzbe. Record the last 900 ms at 0.1 ms resolution and reconstruct all seven cells from observed initial states and timed events. Require all traces silent and non-refractory with reconstruction error ≤1e-6 mV. Do not rank incomplete records.

Measure paired differences in mean and peak membrane voltage. Require both to increase on ≥7/8 pairs with ≥3/4 per initial reward, mean paired mean-voltage gain ≥0.1 mV and mean paired peak gain ≥0.25 mV. Require a sugar peak within 1 mV of −45 mV on ≥7/8 pairs with ≥3/4 per initial reward, and no empty peak that close, for a near-threshold candidate. Report all seven and distinct PAM endpoints. Only a primary passing both gates warrants a fresh cohort near-threshold test. Otherwise decompose the mean difference into initial state, positive and negative timed inputs and distinguish weak sugar drive from opposition before changing the model.

## Results

All 16 physical trials verified. All 112 silent, non-refractory traces reconstructed within 7 × 10⁻¹³ mV. **No relay came within 1 mV in either condition.** Seven relays reached nine distinct PAM endpoints (five left, four right). Three passed the signal criterion, reaching four left and two right endpoints. Both primary cells together reached two left and one right endpoint.

| Relay | Side | Mean gain | Peak gain | Mean / peak wins | Closest sugar gap | Signal |
|---|---|---:|---:|---:|---:|---|
| CB0643 primary | L | 1.253 | 1.923 | 8 / 8 | 5.494 | Yes |
| SMP505 primary | R | 0.122 | 0.087 | 8 / 4 | 4.092 | No |
| CB3199 …581 | L | 0.239 | 0.666 | 8 / 8 | 6.292 | Yes |
| CB3199 …167 | R | 0.104 | 0.486 | 8 / 8 | 6.441 | Yes |
| CB3199 …733 | L | 0.067 | 0.631 | 8 / 8 | 6.316 | No |
| CB3229 | L | 0.036 | 0.315 | 8 / 8 | 6.658 | No |
| CRE065 | R | 0.022 | 0.019 | 8 / 6 | 6.651 | No |

Voltages are mV. Wins count histories out of eight for each metric. Left CB0643 gained 0.0335 from the initial state, 1.2142 from positive events and 0.0049 from changes in negative input. Right SMP505 gained 0.0001, 0.0859 and 0.0358 respectively. These differences leave open the effect of strong inhibition common to both conditions. [49zzbi](49zzbi-ceiling.md) bounds it.

[Windows](49zzbh-windows.csv) · [Summary](49zzbh-summary.csv). Follow the 49zzbe recording command with `--relay-probe` in place of `--apl-probe` for blocks 0 and 1. Run `.venv/bin/python experiments/05_learning/49zzbh_voltage.py`.
