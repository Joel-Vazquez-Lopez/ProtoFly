# 49zd · Does matched memory change locomotion?

## Plan before analysis or replay

Use the unchanged 49s gait and motor mapping, with no input from the seven candidates added. Replay all 120 49zc records. Use 49z and 49za as descriptive comparisons only. Require the fresh 49zc memory gate and minimum upright score ≥0.8 throughout before interpreting a positive result. Verify saved windows against their neural records, and identical positions through the first four windows. The unit is a seed, paired across assignments with odour and source side fixed.

On the final 700 ms (14 windows), measure mean planar path speed in mm/s, fraction of windows below 1 mm/s as a stopping proxy, rate of entries into turns (absolute yaw change ≥0.1 rad per window, include the preceding window for onset detection) per second and persistence (net displacement divided by path length, zero for zero path). Hand-set minimum changes are respectively 1 mm/s, 0.10, 1 onset/s and 0.05. Report the fraction of windows with the controller in stop mode and the fraction of trials with any changed steering command or walking state to locate losses in the mapping.

For a pass require the same direction and at least the minimum change for all four odour × side means of matched minus opposite. Require all ten seed averages to agree strictly in sign (two-sided sign test, ties against, Bonferroni 0.05/4). Require opposite minus baseline below half the minimum in absolute value per odour. Do not select or tune thresholds after inspection. Only a passing endpoint can motivate behavioural mediation in 49ze. Otherwise test neural transmission if 49zc replicates. These open-loop measurements cannot establish choice.

## Reproduction

Run after 49zc. The body script verifies cached gait parameters and neural inputs. Replays can also run one completed seed at a time.

```sh
PYTHONPATH=src:experiments/05_learning .venv-body/bin/python -c 'import importlib; importlib.import_module("49z_body").simulate(range(490201,490211),"49zc")'
.venv/bin/python experiments/05_learning/49zd_action.py
```

## Results · 26 December 2026

**No endpoint passed.** The fresh simulations passed the memory checks. The body positions and orientations agreed through 300 ms. The minimum upright score was 0.903. In 40/40 matched pairs at least one clipped steering target changed. Walking state changed in only 1/40 pairs. The controller spent 0%, 0% and 0.36% of post-update windows stopped under baseline, DM1 reward and DM4 reward respectively.

| Matched minus opposite | DM1 L | DM1 R | DM4 L | DM4 R | Seeds positive / negative / tied |
|---|---:|---:|---:|---:|---:|
| Speed, mm/s | +0.037 | +0.167 | −0.172 | +0.544 | 5 / 5 / 0 |
| Fraction below 1 mm/s | 0 | −0.029 | −0.007 | +0.043 | 3 / 3 / 4 |
| Turn onsets/s | −0.143 | 0 | −1.286 | −0.429 | 5 / 5 / 0 |
| Persistence | −0.004 | +0.011 | +0.007 | +0.044 | 6 / 4 / 0 |

All four opposite controls stayed below the limits. A change in the steering sequence does not imply a reliable action. The walking gate was almost continuously open, leaving little room to detect an increase in walking time. There is no qualifying outcome for behavioural mediation.

The [complete comparison](49zd-test.csv) includes both historical sets as descriptive rows. L1, L4, R1, R4 label source and odour. In 49z, steering changed in 23/24 pairs and walking in 2/24, with 23/24 changing either. In 49za these counts were 24, 2 and 24. Minimum upright scores were 0.913 and 0.905 respectively. Stop fractions in baseline, DM1 and DM4 order were 0%, 0.30%, 0.89% at full intensity and 0.60%, 0%, 0.60% at half intensity.
