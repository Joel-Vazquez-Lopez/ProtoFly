# 49r · Can a common odour component support steering while preserving identity?

## Conditional plan before running

If either narrow channel in 49o fails but broad input in 49p passes, test one fixed mixture. Early 49o trials suggested right bias and early broad trials showed large steering contrasts. Use six new paired seeds 49601–6. Keep the 49o movement settings and narrow cells at 100/20 Hz. Add a common component on the broad antennal population excluding both DM1 and DM4 types, at 20/4 Hz (one fifth of the narrow rate, hand-set). Use the same common component for both odours and both reward assignments. This is a designed sensory stimulus. It gives no reward or correct action to the motor circuit.

Require all 49o walking and steering gates separately for both mixtures. Additionally check whether KC activity still distinguishes the odours under the 49m input proxy. Train on both sides for seeds 49601–3 (six pairs ordered by seed, then left/right), test both sides for 49604–6. Keep the 49m update and gates unchanged for both reward assignments and alternating control. Report the six held-out values per assignment. There are only three independent test seeds because the sides are paired. Report KC active fraction per mixture and side. No MBON weights are changed in the spiking simulation. A joint pass supports a subsequent test of reward learning in a movement context. A failure leaves that combination unvalidated.

## Result · 26 December 2026

**Joint test failed.** DM1 passed steering. DM4 produced the correct relative change across sides on all six seeds, but the left-source command was still rightward. Both assignments passed the memory proxy. The common population comprised 707 left and 714 right sensory neurons. The movement drive and diagnostic lesion were the same as in 49o.

| Mixture and source | DNa02 L | DNa02 R | DNg100 L | DNg100 R | Mean L−R | Walking | Gated turn | Active KCs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DM1 L | 87.33 | 38.83 | 55.00 | 48.67 | +48.50 | 100% | +0.627 | 4.94% |
| DM1 R | 46.67 | 81.00 | 45.67 | 39.50 | −34.33 | 100% | −0.443 | 5.13% |
| DM4 L | 58.67 | 70.67 | 40.17 | 32.00 | −12.00 | 100% | −0.117 | 4.52% |
| DM4 R | 41.17 | 83.17 | 40.50 | 35.00 | −42.00 | 100% | −0.580 | 4.67% |

Paired left-source minus right-source steering differences were +37, +85, +81, +98, +88, +108 for DM1 and +40, +35, +34, +16, +32, +23 for DM4.

### Held-out KC input proxy

Each entry gives DM1 / DM4 input removed. DM1 reward produced a 15.09-point mean gap and DM4 reward a 16.18-point gap. Both favoured the rewarded odour on all six tests. The alternating control gap was 0.14 points. With the fixed left/right presentation order, alternating reward is tied to source side. This control does not exclude every side-dependent strategy.

| Seed and side | DM1 reward | DM4 reward | Alternating |
|---|---:|---:|---:|
| 49604 L | 18.61% / 1.13% | 0.28% / 16.16% | 1.24% / 0.74% |
| 49604 R | 13.31% / 1.09% | 0.31% / 15.42% | 0.74% / 1.11% |
| 49605 L | 17.98% / 1.33% | 0.17% / 17.02% | 1.31% / 0.78% |
| 49605 R | 13.57% / 0.90% | 0.34% / 16.61% | 0.76% / 1.20% |
| 49606 L | 18.69% / 1.06% | 0.17% / 16.92% | 1.51% / 0.77% |
| 49606 R | 14.54% / 0.65% | 0.27% / 16.48% | 0.85% / 0.94% |

Run the [mixture script](../experiments/05_learning/49r_mixture.py) after 49l. See [49s](49s-body.md) for physics and [49t](49t-stronger.md) for a stronger common component.

```sh
for condition in DM1 DM4 report; do
  PYTHONPATH=src python experiments/05_learning/49r_mixture.py "$condition"
done
```
