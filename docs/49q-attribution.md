# 49q · Where does the 49n shortfall arise?

## Plan before analysis

Use the identical 49109–14 split. For each of the 13 target MBON types, sum baseline spikes, the signed spike loss under each matched reward assignment, and the paired DM1 loss under the earlier 49j deletion. Report the difference between the two DM1 losses by type. The original mask was trained on DM1 only, so there is no equivalent DM4 deletion benchmark. Report the minimum integer loss needed at 30%. Compare pooled absolute KC spike-weight input removed to each type, calculated from baseline spikes and nonzero model weights. Ignore timing, recurrence and changes in KC activity after expression for that proxy.

Call a type dominant for the DM1 shortfall against the deletion if the deletion passes on this exact split and the type accounts for over half the net difference. If the deletion itself misses 30%, classify this split as insufficient evidence that the shortfall is unique to the new rule. Also report whether both reward assignments produce a larger fractional loss for their rewarded odour than the opposite assignment on ≥5/6 paired seeds per odour. This secondary check on specificity cannot override the 49n gate.

## Result · 26 December 2026

**The original deletion also failed on these six seeds.** Both manipulations lost exactly 571 of 1,928 DM1 spikes (29.62%). Each was eight spikes short of 579. There is no net gap to assign to one type. For DM4, 49n lost 479 of 1,766, short of 530 by 51. The coincidence of the DM1 totals conceals different contributions from MBON02, MBON09 and MBON26.

MBON07 accounted for 285/571 DM1 and 202/479 DM4 lost spikes. MBON09 supplied 586 baseline DM4 spikes and lost only 52. MBON26 increased for both rewarded odours despite little or no estimated direct KC input removed. This comparison cannot determine whether feedback caused the change.

The secondary specificity comparison passed in 6/6 pairs for each odour. Subtracting the response after matched reward from the response after the opposite reward gave DM1 differences of 91, 58, 85, 56, 116 and 101 spikes, and DM4 differences of 76, 107, 91, 51, 65 and 101. This uses the same held-out split as 49n.

Positive loss means fewer spikes. Input fractions pool all six seeds, whereas 49m averages per-trial fractions. A dash means zero denominator.

| Type | DM1 A | Loss 49n | Loss deletion | Extra loss deletion | DM4 A | Loss 49n | DM1 input 49n / deletion | DM4 input 49n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MBON01 | 0 | 0 | 0 | 0 | 0 | 0 | 28.5% / 29.9% | 33.7% |
| MBON02 | 175 | 94 | 117 | 23 | 208 | 112 | 34.8% / 42.2% | 39.8% |
| MBON03 | 0 | 0 | 0 | 0 | 0 | 0 | 20.0% / 0.0% | 8.0% |
| MBON04 | 0 | 0 | 0 | 0 | 0 | 0 | 0.3% / 0.0% | 0.0% |
| MBON05 | 20 | 19 | 5 | -14 | 3 | 3 | 27.5% / 28.5% | 23.1% |
| MBON06 | 46 | 46 | 46 | 0 | 111 | 111 | 62.9% / 68.0% | 66.4% |
| MBON07 | 573 | 285 | 292 | 7 | 523 | 202 | 37.1% / 43.1% | 35.2% |
| MBON09 | 789 | 148 | 110 | -38 | 586 | 52 | 26.7% / 27.4% | 23.6% |
| MBON21 | 7 | 1 | 3 | 2 | 15 | 3 | 43.4% / 45.7% | 36.7% |
| MBON24 | 7 | 7 | 7 | 0 | 0 | 0 | 50.8% / 53.4% | 68.5% |
| MBON26 | 311 | -29 | -9 | 20 | 320 | -4 | 0.0% / 0.0% | — |
| MBON27 | 0 | 0 | 0 | 0 | 0 | 0 | 52.8% / 0.0% | — |
| MBON29 | 0 | 0 | 0 | 0 | 0 | 0 | — / — | — |
| All | 1928 | 571 | 571 | 0 | 1766 | 479 | 34.4% / 37.7% | 35.1% |

Run the [attribution script](../experiments/05_learning/49q_attribution.py) with `python experiments/05_learning/49q_attribution.py` after 49n.
