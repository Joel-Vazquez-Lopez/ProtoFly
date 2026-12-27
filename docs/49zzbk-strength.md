# 49zzbk · How much positive input would a selective crossing require?

## Plan before analysis

Use the verified 49zzbh events, actual initial state and all recorded negative inputs. Calculate a diagnostic multiplier on all positive arrivals per relay in the late window, leaving timing fixed. Reconstruct the intact voltage within 1e-6 mV. For each window find the infimum multiplier for a strict crossing from the minimum ratio of remaining threshold gap to positive voltage contribution, adding one when using the intact gap. Use infinity for absent positive input. Validate finite thresholds by replay immediately below and above the ratio. Report sugar and empty distributions without choosing a multiplier from the data.

Use fixed multipliers 2 and 4 and require a first crossing on ≥7/8 sugar histories including ≥3/4 per initial reward with no empty crossing. Report the reciprocal screen. Primary cells remain left CB0643 and right SMP505. Treat a primary pass at 2 only as grounds to test the same offline estimate on independent histories before any live intervention. A pass at 4 alone indicates a larger deficit and does not authorize a live gain change. If neither primary passes at 2, trace the strongest positive source for CB0643 and verify whether its model identity and activation represent a plausible endogenous taste route. Never use the sugar label to choose inputs during replay. These multipliers are hand-set sensitivity checks.

## Results

No crossing at 2× in 112 windows. At 4× only left CB0643 passed (8/8 sugar, 0/8 empty). Right SMP505 crossed on all 16 contacts. All five exploratory cells stayed below threshold at both multipliers. No reciprocal pass. Reconstruction error was at most 6.97 × 10⁻¹³ mV. Every finite threshold (72) was bracketed by replay at ±0.00001% relative tolerance. All 40 infinite cases had no positive late arrival.

| Relay | Side | Sugar multiplier min / median / max | Empty multiplier min / median / max |
|---|---|---|---|
| CB0643 | L | 3.38 / 3.51 / 3.95 | ∞ |
| SMP505 | R | 2.35 / 2.42 / 2.77 | 2.25 / 2.51 / 2.89 |
| CB3199 …581 | L | 9.89 / 10.18 / 14.37 | ∞ |
| CB3199 …733 | L | 10.24 / 11.36 / 11.54 | ∞ |
| CB3199 …167 | R | 12.53 / 15.08 / 15.77 | ∞ |
| CB3229 | L | 20.47 / 22.71 / 23.09 | ∞ |
| CRE065 | R | 20.04 / 21.15 / 22.69 | 20.47 / 22.79 / 25.35 |

These are infima with actual initial state and negative input preserved. Only the first crossing is scored. No live gain change. Follow the [LB4b trace](49zzbl-lb4b.md).

[Windows](49zzbk-windows.csv) · [Summary](49zzbk-summary.csv). Steps are zero-based at 0.1 ms in the final 900 ms, −1 means no crossing. Run `.venv/bin/python experiments/05_learning/49zzbk_strength.py` with the 49zzbh archives.
