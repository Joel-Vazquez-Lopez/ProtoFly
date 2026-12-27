# 49zzx · Where does the DM1 reward signal weaken?

## Plan before analysis of 49zzw activity

Distinguish two questions. The live reader ends at MBON spikes. Its errors cannot be caused by a later relay in a pathway the controller bypasses. Native relay and descending activity is measured in parallel. Use the same final 900 ms sample windows. No fitting on 49zzw.

**Decision path.** On episodes 2–6 report DM1 and DM4 separately (20 decisions each). Compare (a) fractional KC drive loss as in 49zzq, (b) negative spike sum of the 30 MBONs, (c) the full 49zzb score and (d) the deployed right-only score. These are parallel comparisons after the KC proxy. Require ≥17/20 and ≥8/10 per target side for each to qualify. Attribute each live miss to movement, nonpositive drive, or positive drive with wrong choice. Report the exact contribution of every MBON to the deployed margin, the largest opposing contributors on DM1 misses and the effect of zeroing each coefficient offline. A positive contribution favours the target. For every cell compute its own fractional KC input loss and measured count difference on the same pair. Reconcile all scores to 1e-7. Do not equate heuristic drive with membrane voltage. A cell can oppose a choice because of its coefficient or its activity.

**Native transmission.** Freeze routes before inspecting new counts. Use all prior 49zh routes with their historical signs. Also use the 49zzg leading right MBON07 pair and right MBON02, individually, to each DNa02 and DNg100. Find a shortest nonzero path maximizing minimum absolute contact count as in 49j. Exclude KC relays and the four disabled DNge054 → DNg100 edges. Expect reduced firing at each of these three sources when rewarded and propagate expected signs by the product of signed edges. Verify every link. These signs are diagnostic hypotheses, not a model of net recurrent input.

Use late offsets +2 and +3 (16 pairs) for each odour independently. Within a matched pair compare the *same odour in the same position and presentation slot* when rewarded versus unrewarded. Compute expected-sign × (rewarded spikes − unrewarded spikes). Call a stage reliable for that odour only when its mean is ≥1 spike, at least 12/16 differences are strictly positive and ≥5/8 positive on each stimulus side. Report both sides and the first failing stage per path. Zero-baseline fork contrasts must be zero. Also report paired contrasts at +1 and unthresholded left/right motor changes. Separate source failure from a passing source followed by a weak relay. Count routes passing end to end for each odour. These are descriptive estimates with shared nodes and repeated histories. Neither a failing threshold nor a passing route proves absence or causality.

**Next decision.** If the live reader misses DM1 with positive drive, test whether individual spike contributions oppose it consistently across historical data before attempting any controller modification. If native transmission is weak, test distributed information in those stages using an independent historical fit. Keep failures even when a diagnostic alternative succeeds.

## How to read the trace

The [frozen route map](49zzx-routes.csv) includes signed incoming contact counts. A negative incoming value reverses the hypothesized direction on the twelve shortest motor routes. The twenty historical routes retain the original empirical signs from 49zh. Some cells occur on several paths. Counts of paths are descriptive.

For each sample and MBON, multiply each presynaptic KC count by the corresponding positive [connection strength](49zzx-weights.npz). Sum these products to obtain the unmodified drive. The lost fraction is the same sum weighted by the applied fractional depression, divided by unmodified drive. Zero drive has no defined fraction and is left missing. The pooled loss uses the sum of all inputs before division. Common weight multipliers cancel. This estimate ignores spike timing, inhibition and recurrence.

For a matched late pair, compare DM1 in the branch that rewards DM1 against DM1 in the other branch. Then repeat for DM4. Multiply each difference by its expected sign. The [delta table](49zzx-deltas.csv) contains raw rewarded-minus-unrewarded spikes. The [stage table](49zzx-stages.csv) reports raw means, signed means, strictly positive counts, unchanged counts, left and right stimulus contrasts, and the first weak stage. Its side field identifies the cell hemisphere. [Route summary](49zzx-summary.csv) records the first failure per path.

[Per-decision margins](49zzx-decisions.csv) · [Reader comparison](49zzx-comparison.csv) · [Per-cell attribution](49zzx-cells.csv) · [All input fractions and contributions](49zzx-attribution.npz)

Rebuild the map with `.venv/bin/python experiments/05_learning/49zzx_routes.py` using the existing 49j graph, annotations and 49zy arrays. Run the measurement commands in [49zzw](49zzw-balanced.md). All decision margins use the scheduled target. The side and order of a sample can change from episode to episode.

## Results on episodes 2–6

| Score | DM1 overall (left, right) | DM4 overall (left, right) |
|---|---|---|
| Fractional drive loss | 20/20 (10, 10) | 18/20 (8, 10) |
| Negative sum of 30 MBON counts | 10/20 (7, 3) | 17/20 (10, 7) |
| Full fixed score | 15/20 (8, 7) | 20/20 (10, 10) |
| Live right-only score | 18/20 (9, 9) | 20/20 (10, 10) |

The input proxy and live reader passed for both odours. Negative total failed both, the full reader failed DM1. The two DM1 errors had positive input margins and wrong spike choices. The two right MBON07 cells normally helped DM1 (+0.089 and +0.067 mean score contributions), but averaged −0.120 and −0.073 on those two errors. The right MBON02 cell averaged −0.056 on the errors. The top contributor on misses was also important for correct decisions. [Removing its coefficient](49zzy-population.md) made the overall result worse. The median live margin was +0.150 for DM1 versus +0.493 for DM4.

## Native paths on late pairs

**All three leading MBONs carried a reliable DM1 history contrast. None of the twelve selected motor routes passed at every stage.** Matched DM1 responses fell by 13.38 and 8.44 spikes in right MBON07 cells ending 363 and 956, with the expected direction on 15/16 and 16/16 pairs. Right MBON02 fell by 4.00 spikes, with 14/16 in the expected direction. The same three source tests failed for DM4 (9, 11 and 6 of 16). Strong DM1 reward modulation can coexist with a poor absolute DM1 choice margin. The former compares the same odour under different histories. The latter compares two different odours.

![The twelve motor paths, with the first failed response criterion outlined](49zzx-motor.png)

Nine DM1 paths first fell below threshold at the first relay. CB1308 and SMPp&v1A_P03 never changed spike counts, and PPM1201 increased on only 6/16 pairs. The other three paths ran through right LHCENT3, which gained 3 spikes on average and increased on 14/16 pairs. CRE012 then passed the direction test on only 8/16 pairs and SMP456 never changed. [Incoming activity](49zzac-input.md) distinguishes silent relays from opposing inputs. Of the 20 previously selected historical routes, two first failed at the source and eighteen at the first relay for DM1. All 20 first failed at the source for DM4.

| Motor neuron | DM1 mean change | DM4 mean change |
|---|---:|---:|
| Left DNa02 | −5.250 | +4.688 |
| Right DNa02 | +1.063 | −1.438 |
| Left DNg100 | −3.813 | +0.750 |
| Right DNg100 | −4.875 | +0.750 |

The changes are rewarded minus unrewarded spikes during sampling. A later motor response can occur even where an intermediate relay was silent. Alternative paths, recurrence and common input remain possible. The path screen does not establish a causal chain. A given motor neuron can have different expected signs on different paths. The diagram therefore scores each path separately.

At +1, the first sample after different taste outcomes, the mean DM1 contrasts in MBON07 …363, MBON07 …956 and MBON02 …340 were −8.375, −6 and −4.25 spikes. DM4 contrasts were −1.25, −0.75 and 0. The fork itself had zero differences. The [voltage follow-up](49zzad-voltage.md) detected a DM1 effect in silent CB1308 beneath firing threshold.
