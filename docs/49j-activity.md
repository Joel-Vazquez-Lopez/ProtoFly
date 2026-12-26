# 49j · Which cells lost spikes, and where does activity change?

## Plan and pass criteria, written before running

Replay [49h](learning.md) in the intact brain with its hand-set KC → MBON scale ×5, DM1 (CS+) and DM4 (CS−), 38 sensory cells each at 100 Hz, 1 s trials counting spikes from 100 ms. Use seeds 49001–3 to identify Kenyon cells active in at least two trials for DM1 only. Compare baseline A, hand-set deletion B of their targeted weights (factor zero), and C deleting as many randomly chosen cells' weights from the pool inactive by the same criterion for both odours (RNG 49). Use matched seeds 49004–6, once per condition and odour. No reward simulation, body lesion, actuator gains or new learning rule. Save whole-brain counts locally.

1. **Replay gate.** Require the same 113 selected cells by count and all 24 rounded group means from the 49h log (target and other MBONs, DNa02, DNg100). Report discrepancies before interpreting. Require exact reconciliation of per-cell and pooled losses for each seed.
2. **Attribution.** For all 30 target MBONs report signed A minus B counts and share of the net DM1 loss, retaining increases as offsets. Split by side and zero versus nonzero output sign. Call a group dominant if it explains over half the net loss. Rank positive contributors and trace the smallest prefix covering at least 80% of gross losses, including ties. Report each seed, DM4 and C.
3. **Propagation.** For each leading source and each of four targets, trace a shortest nonzero route maximising the smallest synapse count as in 49i, excluding KC relays. Also enumerate every nonzero two-edge route from the full set. Count distinct relays by target. For a descriptive relay response require a DM1 B−A change of at least one mean spike, same direction in at least two paired trials and strictly larger in magnitude than DM4 and both C changes. Flag silent relays (zero DM1 spikes throughout A and B). Report the 49i example relays even if their source is outside the leading set. Co-occurrence cannot identify causal paths.
4. **Side-specific gate.** For each DNa02 and DNg100 separately require absolute mean DM1 change ≥20% and ≥1 spike, same direction in at least two trials, DM4 <10% and both controls ≤5% in magnitude. Divide changes by max(baseline mean, 1 spike). Report L−R and L+R. Flag masked opposition only if both sides pass in opposite directions and pooled change is below 20%. These are diagnostic cutoffs chosen by hand. Three paired seeds support descriptive comparisons only.

If zero-output cells dominate, investigate transmitter mapping first. Otherwise locate the first weak stage along the leading paths and check side differences before changing the model. A side-specific response cannot by itself establish learning or authorise experiment 50.

## Result · 26 December 2026

**The replay passed. All four descending cells failed the response criterion.** The largest source changes were in MBON07. Its four cells together accounted for 143 of 298 net lost spikes (48.0%). Two right MBON07 cells and the right MBON02 cell alone accounted for 148 (49.7%). The two zero-output cells from 49i accounted for only 2 (0.7%), both from left MBON05. Transmitter gaps in those two cells cannot explain most of this loss.

### Replay and attribution

All 24 rounded means matched 49h. The same selection rule yielded 113 cells. The random control C reproduced every baseline neuron count in the measured windows. It sampled cells classified as inactive, so it is a weak test of specificity against deleting other active inputs. Brian2 warned that the local weight variable shared a name with its internal synaptic variable and used the internal one.

| DM1 target MBONs | 49004 | 49005 | 49006 | Total |
|---|---:|---:|---:|---:|
| A baseline | 309 | 305 | 328 | 942 |
| B deletion | 200 | 201 | 243 | 644 |
| A−B reconciled across 30 cells | 109 | 104 | 85 | 298 |

The mean fell from 314 to 214.67 (−31.6%). Fourteen cells lost 301 spikes in aggregate. Left MBON21 gained three. Nine cells accounted for 264 of 301 gross losses (87.7%, including the tie at 14 spikes). All nine lost spikes in every DM1 trial. Right cells supplied 217 of 298 net lost spikes (72.8%), left cells 81 (27.2%). The 28 cells with nonzero outputs supplied 296 (99.3%). [49k](49k-inputs.md) shows that the left side had the larger *proportional* reduction.

### Left and right readouts

All changes below are B−A or C−A. The three paired values follow seed order 49004–6. Other entries are means over those seeds in spikes per 900 ms. L−R and L+R follow their cell pair.

| Cell or readout | DM1 A → B | DM1 B−A by seed | DM4 Δ | C Δ DM1 / DM4 | Side gate |
|---|---:|---|---:|---:|---:|
| DNa02 L | 53.67 → 50.33 | -2, -24, 16 | +2.00 | +0.00 / +0.00 | fail |
| DNa02 R | 71.00 → 77.67 | 7, 16, -3 | -2.67 | +0.00 / +0.00 | fail |
| L−R | -17.33 → -27.33 | -9, -40, 19 | +4.67 | +0.00 / +0.00 |  |
| L+R | 124.67 → 128.00 | 5, -8, 13 | -0.67 | +0.00 / +0.00 |  |
| DNg100 L | 1.33 → 1.33 | 2, -2, 0 | +0.00 | +0.00 / +0.00 | fail |
| DNg100 R | 1.00 → 1.00 | 1, -1, 0 | +0.00 | +0.00 / +0.00 | fail |
| L−R | 0.33 → 0.33 | 1, -1, 0 | +0.00 | +0.00 / +0.00 |  |
| L+R | 2.33 → 2.33 | 3, -3, 0 | +0.00 | +0.00 / +0.00 |  |

Left DNa02 fell 6.2% and right DNa02 rose 9.4%. Neither cleared 20%. The L−R change averaged −10 spikes but reversed in the last trial. **Masked opposition failed.** Walking started near zero and both means were unchanged. The two sides shifted together across seeds. The whole-window counts cannot establish a turn in the body's 50 ms control windows.

### From MBONs to relays

There were 216 two-edge routes across all sources. The counts below refer to distinct relays within each target. A relay can serve multiple targets. The last column counts routes from the nine leading cells alone.

| Target | All routes | Relays | Silent | Responsive | Leading routes |
|---|---:|---:|---:|---:|---:|
| DNa02 L | 86 | 51 | 17 | 11 | 1 |
| DNa02 R | 91 | 50 | 11 | 17 | 2 |
| DNg100 L | 18 | 14 | 9 | 3 | 0 |
| DNg100 R | 21 | 15 | 10 | 4 | 2 |

Only MBON09 cells supplied those five leading routes. Both CRE021 relays to steering were silent. Two right MBON09 cells reached right DNg100 through right LAL193. That relay rose from 4.67 to 6 spikes, while right DNg100 stayed at one on average.

The two largest contributors, right MBON07 cells, had **no two-edge route** to any target. On the selected paths to right DNa02, both CB1308 and CB0356 were silent. Toward left DNa02, right PPM1201 increased by 3.33 spikes, followed by silent MBON20 and CL322. The same PPM1201 also led to silent VES077 and AN_multi_12 on the two walking routes. For right MBON02, right LHCENT3 changed by +6, −1 and 0, failing consistency.

In the 49i examples, both MBON27 cells and their relays DNa03 L and DNbe003 R were silent. Right LAL051 rose by six spikes even as right MBON26 fell by 4.33 on average. These comparisons show why the strongest structural paths alone can mislead. The experiment changed many inputs together, so no individual path has been shown to cause a target change.

<details>
<summary>All 30 sources ranked by net DM1 loss</summary>

Positive shares indicate lost spikes. Duplicate type and side labels include root IDs.

| Cell or readout | DM1 A → B | DM1 B−A by seed | DM4 Δ | C Δ DM1 / DM4 | Share of net loss |
|---|---:|---|---:|---:|---:|
| MBON07 R (720575940623381956) | 33.33 → 15.67 | -15, -16, -22 | -1.33 | +0.00 / +0.00 | +17.79% |
| MBON07 R (720575940628783363) | 42.67 → 26.33 | -21, -10, -18 | -0.67 | +0.00 / +0.00 | +16.44% |
| MBON02 R | 26.67 → 11.33 | -14, -15, -17 | -0.67 | +0.00 / +0.00 | +15.44% |
| MBON07 L (720575940617302365) | 9.00 → 0.00 | -6, -11, -10 | +0.33 | +0.00 / +0.00 | +9.06% |
| MBON09 R (720575940630864847) | 69.33 → 62.33 | -9, -6, -6 | -0.67 | +0.00 / +0.00 | +7.05% |
| MBON06 R | 7.33 → 0.33 | -3, -10, -8 | +6.33 | +0.00 / +0.00 | +7.05% |
| MBON09 L (720575940629422086) | 6.67 → 0.33 | -6, -7, -6 | +1.33 | +0.00 / +0.00 | +6.38% |
| MBON09 R (720575940610964946) | 54.00 → 49.33 | -9, -4, -1 | -1.00 | +0.00 / +0.00 | +4.70% |
| MBON07 L (720575940652390134) | 5.00 → 0.33 | -4, -5, -5 | +0.33 | +0.00 / +0.00 | +4.70% |
| MBON26 R | 16.00 → 11.67 | -12, -4, 3 | -0.33 | +0.00 / +0.00 | +4.36% |
| MBON26 L | 37.33 → 33.33 | -8, -13, 9 | +1.67 | +0.00 / +0.00 | +4.03% |
| MBON09 L (720575940629856515) | 3.33 → 0.33 | -3, -4, -2 | +0.00 | +0.00 / +0.00 | +3.02% |
| MBON05 L | 2.67 → 2.00 | 0, 1, -3 | +0.00 | +0.00 / +0.00 | +0.67% |
| MBON24 L | 0.33 → 0.00 | 0, -1, 0 | +0.00 | +0.00 / +0.00 | +0.34% |
| MBON29 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON27 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON04 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON21 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON27 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON24 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON01 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON02 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON03 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON03 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON04 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON05 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON06 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON01 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON29 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | +0.00% |
| MBON21 L | 0.33 → 1.33 | 1, 1, 1 | -0.67 | +0.00 / +0.00 | -1.01% |

</details>

<details>
<summary>All 36 selected shortest paths and relay activity</summary>

Numbers before arrows are signed synapse counts in the model. The same source can reach a different relay on its way to each target.


**DNa02 L**

- MBON07 R (720575940623381956) -32 → PPM1201 R (720575940610941906) +54 → MBON20 R -31 → CL322 R +48 → DNa02 L
- MBON07 R (720575940628783363) -25 → PPM1201 R (720575940610941906) +54 → MBON20 R -31 → CL322 R +48 → DNa02 L
- MBON02 R -95 → LHCENT3 R -16 → CRE012 R -23 → DNa02 L
- MBON07 L (720575940617302365) -7 → CB1308 L +41 → CB0356 L +20 → DNa02 L
- MBON09 R (720575940630864847) -77 → SMP163 R -45 → AOTU019 R -222 → DNa02 L
- MBON06 R -23 → LHMB1 L -74 → MBON31 L -26 → DNa02 L
- MBON09 L (720575940629422086) -8 → CRE021 L -18 → DNa02 L
- MBON09 R (720575940610964946) -81 → SMP163 R -45 → AOTU019 R -222 → DNa02 L
- MBON07 L (720575940652390134) -10 → CB1308 L +41 → CB0356 L +20 → DNa02 L

**DNa02 R**

- MBON07 R (720575940623381956) -19 → CB1308 R +23 → CB0356 R +17 → DNa02 R
- MBON07 R (720575940628783363) -15 → CB1308 R +23 → CB0356 R +17 → DNa02 R
- MBON02 R -57 → SMPp&v1A_P03 R -45 → LAL012 R +31 → DNa02 R
- MBON07 L (720575940617302365) -59 → CB3369 L (720575940626220925) +12 → MBON32 L -48 → DNa02 R
- MBON09 R (720575940630864847) -39 → MBON01 R -66 → MBON32 L -48 → DNa02 R
- MBON06 R -36 → APL L -18 → MBON32 L -48 → DNa02 R
- MBON09 L (720575940629422086) -8 → CRE021 L -10 → DNa02 R
- MBON09 R (720575940610964946) -7 → CRE021 R -9 → DNa02 R
- MBON07 L (720575940652390134) -53 → CB3369 L (720575940626220925) +12 → MBON32 L -48 → DNa02 R

**DNg100 L**

- MBON07 R (720575940623381956) -32 → PPM1201 R (720575940610941906) +9 → VES077 R +22 → DNg100 L
- MBON07 R (720575940628783363) -25 → PPM1201 R (720575940610941906) +9 → VES077 R +22 → DNg100 L
- MBON02 R -95 → LHCENT3 R -10 → SMP456 R +14 → DNg100 L
- MBON07 L (720575940617302365) -10 → PPM1201 L (720575940631700731) +24 → CB0655 R +14 → DNg100 L
- MBON09 R (720575940630864847) -77 → SMP163 R -44 → CB0529 R +210 → DNg100 L
- MBON06 R -14 → MBON30 L -17 → CB0039 R +24 → DNg100 L
- MBON09 L (720575940629422086) -99 → CRE100 L -27 → CB0039 R +24 → DNg100 L
- MBON09 R (720575940610964946) -81 → SMP163 R -44 → CB0529 R +210 → DNg100 L
- MBON07 L (720575940652390134) -8 → PPM1201 L (720575940631700731) +24 → CB0655 R +14 → DNg100 L

**DNg100 R**

- MBON07 R (720575940623381956) -32 → PPM1201 R (720575940610941906) +7 → AN_multi_12 L -162 → DNg100 R
- MBON07 R (720575940628783363) -25 → PPM1201 R (720575940610941906) +7 → AN_multi_12 L -162 → DNg100 R
- MBON02 R -95 → LHCENT3 R -10 → SMP456 R +15 → DNg100 R
- MBON07 L (720575940617302365) -10 → PPM1201 L (720575940631700731) +24 → CB0655 R +13 → DNg100 R
- MBON09 R (720575940630864847) -14 → LAL193 R +6 → DNg100 R
- MBON06 R -7 → LHPV7c1 L +11 → PVLP114 L +71 → DNg100 R
- MBON09 L (720575940629422086) -99 → CRE100 L -130 → CL212 R +25 → DNg100 R
- MBON09 R (720575940610964946) -18 → LAL193 R +6 → DNg100 R
- MBON07 L (720575940652390134) -8 → PPM1201 L (720575940631700731) +24 → CB0655 R +13 → DNg100 R

The relay gate uses the paired criterion in the plan. Silent means no DM1 spikes in A or B.

| Cell or readout | DM1 A → B | DM1 B−A by seed | DM4 Δ | C Δ DM1 / DM4 | Relay gate |
|---|---:|---|---:|---:|---:|
| MBON32 L | 0.33 → 0.33 | 0, -1, 1 | +0.00 | +0.00 / +0.00 | fail |
| PPM1201 R (720575940610941906) | 5.33 → 8.67 | 7, 5, -2 | +0.00 | +0.00 / +0.00 | pass |
| MBON20 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| CL322 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| CB0529 R | 2.67 → 2.33 | 1, 0, -2 | +0.33 | +0.00 / +0.00 | fail |
| CL212 R | 27.00 → 30.00 | 3, 6, 0 | -3.00 | +0.00 / +0.00 | fail |
| CB1308 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| MBON30 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| VES077 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| PVLP114 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| DNa03 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| SMP456 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| MBON01 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| LAL012 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| APL L | 81.67 → 77.00 | 2, -8, -8 | -3.00 | +0.00 / +0.00 | pass |
| LHPV7c1 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| CB0356 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| CB3369 L (720575940626220925) | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| LAL051 R | 85.67 → 91.67 | 6, 5, 7 | +2.33 | +0.00 / +0.00 | pass |
| SMPp&v1A_P03 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| DNbe003 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| CB1308 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| LHMB1 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| CRE021 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| CB0356 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| SMP163 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| CB0655 R | 37.00 → 36.00 | 2, 3, -8 | -0.67 | +0.00 / +0.00 | fail |
| CB0039 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| AOTU019 R | 50.67 → 46.33 | 0, -2, -11 | +0.33 | +0.00 / +0.00 | pass |
| LAL193 R | 4.67 → 6.00 | -1, 2, 3 | +0.67 | +0.00 / +0.00 | pass |
| PPM1201 L (720575940631700731) | 0.67 → 0.00 | -1, -1, 0 | +0.00 | +0.00 / +0.00 | fail |
| CRE021 R | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| AN_multi_12 L | 0.00 → 0.00 | 0, 0, 0 | +0.00 | +0.00 / +0.00 | silent |
| LHCENT3 R | 118.33 → 120.00 | 6, -1, 0 | +0.00 | +0.00 / +0.00 | fail |
| MBON31 L | 1.00 → 1.67 | -3, 1, 4 | +0.00 | +0.00 / +0.00 | fail |
| CRE012 R | 1.00 → 0.33 | -1, -1, 0 | +0.00 | +0.00 / +0.00 | fail |
| CRE100 L | 0.00 → 0.33 | 0, 0, 1 | -0.33 | +0.00 / +0.00 | fail |

</details>

## Reproduction

Use the [brain environment and local data](../README.md#run-locally) with NumPy, pandas, SciPy, Brian2 and pytest. From the repository root run

```sh
python -m pytest -q experiments/05_learning/49j_checks.py
PYTHONPATH=src python experiments/05_learning/49j_replay.py
python experiments/05_learning/49j_analyse.py
```

The [replay](../experiments/05_learning/49j_replay.py) saves whole-brain spike counts, neuron IDs, selection indices and signed pair counts in `results/exp49j.npz`. The [analysis](../experiments/05_learning/49j_analyse.py) checks the rounded 49h means and writes `results/49j_counts.csv` and `results/49j_routes.csv`. The latter lists all two-edge routes, their signed synapse counts and relay classifications. Raw files stay local. The [checks](../experiments/05_learning/49j_checks.py) cover opposite side effects, response thresholds, disconnected sources and path selection.
