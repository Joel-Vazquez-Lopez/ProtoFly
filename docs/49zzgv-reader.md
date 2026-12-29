# 49zzgv · Can the reader dispense with direct KC totals?

## Plan before analysis

49zzgu found overlapping terms with no unique priority. Test one simpler reader by zeroing both direct KC coefficients, without refitting. Keep every KC and KC synapse active in the network. Replay original and MBON-only scores on 49zzgj (12 targets), 49zzgt (pair), 49zzgo (ten) and all four 49zzgs second-choice conditions. Require exact original choices and score agreement within 1e-7. Report ties, early and late outcomes, and every changed choice on archived histories.

For advancement of either the 12-target or pair protocol require zero ties, ≥20/24 acquisition, ≥7/8 stable and omission returns, ≥14/16 late per arm, ≥12/16 late triples, ≥6/8 per initial reward and ≥1 per history. Require ≥14/16 one-step choices with ≥7/8 per odour and ≥4 more than the no-plasticity condition under the same reader. Prefer 12 targets if both qualify. Any change to earlier choices can invalidate later feedback, so require a live follow-up before behavioral claims. If neither passes, retain the original 12-target protocol and focus on native feedback.

## Results · retain the original reader

Original scores and choices reconstructed successfully. No ties occurred. With both direct KC coefficients zero, the baseline, pair and ten each scored 13/16 on the fresh second choices versus 11/16 without plasticity. All missed the required absolute score and advantage.

| Archived spikes | Changed choices | Acquisition | Stable | Omission return | Late move / omit / stay | Late triples |
|---|---:|---:|---:|---:|---:|---:|
| Twelve | 21/156 | 21/24 | 8/8 | 7/8 | 15 / 13 / 14 | 11/16 |
| Pair | 43/156 | 18/24 | 8/8 | 5/8 | 12 / 11 / 14 | 6/16 |
| Ten | 41/156 | 13/24 | 5/8 | 6/8 | 10 / 11 / 8 | 4/16 |

The pair recovered both stable decisions but lost nine late triples on balance. These are fixed recordings with the original feedback histories. Neither simplified protocol merits a live run. Keep the 12-target reference and investigate the missing native reward signal.

Run experiments/05_learning/49zzgv_reader.py from the repository root. [Second choices](49zzgv-first.csv) · [Comparison](49zzgv-summary.csv) · [Every change](49zzgv-changes.csv)
