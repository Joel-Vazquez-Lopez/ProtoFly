# 49zzbz · Can symmetric odour sampling preserve the reward decision?

## Plan before recording

All 37 gains after omitting MBON09 favoured a right target and all 21 losses involved a left target. Keep the 49zzbw reader, neural seeds, presentation order and recorded pre-decision memory fixed. On all 40 CB0573 episodes 2–6 and 32 late decisions, replay just the two initial 1 s samples with equal rates on both sides. Average the two nominal side rates (100/20 to 60 Hz for odour-specific inputs, 50/10 to 30 Hz for shared inputs), retaining the original distance scale of 0.5. Report side counts and nominal total changes due to population imbalance. This is an engineered way to isolate position during sampling. The standard approach and contact code remain directional. No walking or memory updates in this diagnostic.

Verify stored original scores, unchanged memory and reconstructed probe scores within 1e-7. Require ≥17/20 early decisions per odour with no loss versus the original per odour, ≥3/4 returns per initial odour, ≥6/8 late joint pairs per initial odour with ≥1 per history, no loss in returns or late pairs per initial odour, and a strict gain on right DM1 early decisions. Count ties as failures. Report per-side and per-slot results, including the two records potentially affected by incorrect feedback. Require all gates before considering a live test. Otherwise retain directional sampling and distinguish loss of identity, score shifts and sample order. These histories were used to motivate the test.

## Results

All 72 replays verified. No ties. **The probe failed the required early right DM1 improvement.** Right DM1 stayed at 7/10, gaining one first-slot success and losing one second-slot success. Late paired scores improved from 9/16 to 13/16 on fixed memories. Keep the live sampling unchanged.

| Target and phase | Original left first / second | Probe left first / second | Original right first / second | Probe right first / second |
|---|---:|---:|---:|---:|
| DM1 early, each /5 | 4 / 5 | 5 / 5 | 4 / 3 | 5 / 2 |
| DM4 early, each /5 | 5 / 5 | 5 / 5 | 5 / 5 | 5 / 5 |
| DM1 late, each /4 | 3 / 4 | 2 / 4 | 1 / 1 | 3 / 4 |
| DM4 late, each /4 | 4 / 4 | 4 / 4 | 4 / 4 | 4 / 4 |

Returns changed from 2/4 and 4/4 to 3/4 and 4/4. Late pairs changed from 4/8 and 5/8 to 7/8 and 6/8, with the minimum per history rising from zero to one. In the two false-feedback follow-ups, the +2 margin stayed negative (−0.675 to −0.504) and +3 reversed (−0.106 to +0.058).

Receptors left/right were 16/22 for DM1, 19/19 for DM4 and 707/714 shared. With the 0.5 sampling scale, total nominal input rates were 22,265 and 22,645 spikes/s for DM1 left and right, 22,385 and 22,525 for DM4. Symmetric input gave 22,455 for either. This changes intensity slightly as well as removing the location cue.

[Records](49zzbz-results.csv) · [Summary](49zzbz-summary.csv) · [Counts](49zzbz-replay.npz) · [Identity check](49zzca-identity.md). Run `PYTHONPATH=src .venv-body/bin/python experiments/05_learning/49zv_taste.py --block 0 --symmetric-sniff` and repeat for block 1. Then run `.venv/bin/python experiments/05_learning/49zzbz_sniff.py`.
