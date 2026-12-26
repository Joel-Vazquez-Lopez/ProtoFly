# 49zh · Active routes and a test of steering

## Plan before screening

Freeze the 49z brain, conditional memory, lesion, hand-set rates and gait. Pool 49z test and 49zc (16 seeds) for discovery. Use 490301–310 once for independent full-strength validation, all four stimuli with baseline and both assignments. Verify prefixes, motor windows through 300 ms and the 49zc MBON gate.

**Active routes.** From eligible MBONs follow nonzero edges respecting the lesion for at most four hops. Require each node to have a consistent mean matched-minus-opposite sign across four stimulus conditions, absolute mean ≥0.5 spikes each and ≥12/16 seed averages with that sign. Keep a shortest path for each reachable descending neuron. Rank by minimum absolute endpoint effect, then root ID. Lock the top 20 or all available. This lower threshold screens for distributed signals. It does not revise the failed single-cell test. Report which paths retain all four signed means ≥0.5 at every node on fresh seeds. This is descriptive and cannot establish mediation.

**Engineering test.** Can a decoder acting on a single neural observation drive the body? Fit separate reward-match and source-side ridge classifiers on discovery assignment trials only. Use total counts during 100–1000 ms, no baseline subtraction at inference. For match use locked descending endpoints, for side all descending cells. Standardise with discovery mean and SD (floor 1), include balanced ±1 labels and ridge penalty 10 on the sum of squared errors. Predeclare a parallel diagnostic positive control using the four replicated 49zc direct cells instead of descending endpoints for match. No inference-time access to stimulus, side, assignment, or a paired trial. Lock features and weights before fresh simulation.

Require each classifier to score ≥90% overall on 80 assignment observations, ≥8/10 correct per assignment × odour × side and ≥36/40 correct on baseline (unmatched for reward). Require the predicted match score to rise in all ten seed averages with matched reward, and ≥8/10 paired binary switches in each stimulus. Test the descending branch first. Use the direct-cell control if it alone qualifies, explicitly as an engineered bypass. Neither result implies native steering.

**49zi · Physical response.** Only after validation, run the highest-priority passing branch. Use a separate 900 ms action after sampling. Replay that observation's DNg100 walking windows. Replace the steering input with decoded side (+ left) times a constant target of 0.8 if classified matched and 0.2 otherwise, preserving filtering and physics. The hand-set gain implements the desired action explicitly. Also run a memory-blind control using 0.2 throughout. No tuning on validation. Require in each stimulus ≥9/10 correctly directed matched turns, mean path ≥5 mm, upright ≥0.8 throughout, matched-minus-opposite mean source-oriented yaw ≥0.10 rad and ≥8/10 positive pairs. Require positive mean advantage on ≥9/10 seeds and absolute blind advantage <0.10 rad per stimulus. Report opposite and baseline steering. This tests a delayed motor response, not simultaneous choice, native learning or navigation. Keep experiment 50 gated.

## Discovery and implementation

Eight of 17 eligible MBONs met the screen, with 699 active nodes overall and 34 reachable descending neurons. The [20 selected routes](49zh-routes.csv) and [coefficients](49zh-weights.csv) were locked in f426258. Edge signs are ignored for distance. The initial unweighted search warned about negative synaptic weights, so the locked version explicitly uses absolute weights for graph search. Path membership requires aligned responses across stimuli within a cell, not identical signs between cells.

The two classifiers are supervised engineering additions. Ridge training uses 128 observations and 1,303 descending cells for side. The selected match model and side model see one observation each at test time. The body starts from reset after sampling. Identical steering targets and identical binary walking sequences are simulated once because these completely determine the gait inputs. Reports count observations, not independent physics runs. The blind control retains the decoded side and the recorded walking sequence.

### Secondary distance test specified before validation results

A larger turn may not bring the fly closer. For each physical replay, locate a virtual point 15 mm directly lateral to the initial heading on the actual source side. This evaluation point never enters the controller. Report initial minus final planar distance and compare matched versus opposite progress. Require mean gain ≥1 mm in each stimulus, ≥8/10 positive pairs per stimulus, ≥9/10 positive seed averages, mean matched progress above zero in each stimulus and absolute blind gain below 1 mm in each. These hand-set geometric criteria do not simulate an odour field or sensor feedback.

## Reproduction

Use the local 49z environment and the same annotation and result files as 49zc. Keep the published weights fixed for validation. Only rerun discovery to check that the historical data reproduce the lock.

```sh
.venv/bin/python experiments/05_learning/49zh_active.py
git diff --exit-code docs/49zh-weights.csv docs/49zh-routes.csv
PYTHONPATH=src .venv/bin/python experiments/05_learning/49z_trials.py baseline,local_DM1,local_DM4 --downstream --active
PYTHONPATH=src .venv/bin/python experiments/05_learning/49zh_validate.py
```

Only after a passing branch is exported, run the physical test.

```sh
PYTHONPATH=src .venv-body/bin/python experiments/05_learning/49zi_body.py
PYTHONPATH=src .venv/bin/python experiments/05_learning/49zi_body.py --report
```

The optional [readout](../src/protofly/agents/conditional_readout.py) aligns model coefficients by exact integer root ID. The validator compares single-observation inference to the batch scores and steering targets on every trial for a selected branch. The existing default steering readout stays unchanged.

## 49zh results · 26 December 2026

**The side decoder and direct-cell control passed. The descending match decoder failed.** Across 120 fresh observations the prefixes and early motor and monitored windows agreed. Target MBON activity dropped 53.11% for DM1 reward and 50.64% for DM4 reward, each decreasing on 20/20 matched trials. Both unrewarded totals were unchanged.

| Locked score | Correct assignment observations | Correct baseline | Correct paired switches, DM1 L/R | DM4 L/R |
|---|---:|---:|---:|---:|
| Side from descending population | 80/80 | 40/40 | — | — |
| Match from 20 descending cells | 58/80 | 26/40 | 8/10, 4/10 | 5/10, 3/10 |
| Match from four direct cells | 80/80 | 40/40 | 10/10, 10/10 | 10/10, 10/10 |

Both match scores rose on all ten seed averages. Only the four-cell score reliably classified individual observations. The [trial scores](49zh-scores.csv) are signed linear outputs, not probabilities. Positive predicts left for side or matched for either memory readout. The match control uses AL-MBDL1, CRE050, LHPV7c1 and PPL107.

[Five of the 20 paths](49zh-path-test.csv) kept at least half a signed spike per condition at every node. The paths were right MBON09 through left CRE100 to both DNg104 cells and DNge150, right MBON09 through right LAL193 to DNge138, and right MBON02 through right CRE011 to left DNg13. Left CRE100 is distinct from the silent right CRE100 in 49zg. This exploratory result does not establish a causal relay.

## 49zi results · 26 December 2026

**Delayed steering and the secondary distance test passed with the direct-cell bypass.** All matched, opposite and baseline trials turned toward the stimulus. Blind replay also turned correctly on every trial. The improvement is in turn magnitude and proximity, not binary direction accuracy. Every stimulus had 10/10 positive pairs for yaw and for progress. All ten seed averages improved on both measures.

| Stimulus | Yaw matched / opposite (rad) | Yaw gain (rad) | Progress matched / opposite (mm) | Progress gain (mm) |
|---|---:|---:|---:|---:|
| DM1 L | 2.053 / 0.134 | 1.919 | 10.191 / −2.318 | 12.509 |
| DM1 R | 1.624 / 0.614 | 1.010 | 2.531 / −7.231 | 9.762 |
| DM4 L | 2.053 / 0.134 | 1.919 | 10.191 / −2.318 | 12.509 |
| DM4 R | 1.645 / 0.616 | 1.029 | 2.537 / −7.265 | 9.802 |

Baseline means equalled opposite means. The largest absolute blind differences were 0.0027 rad and 0.0073 mm. Minimum mean path was 11.60 mm and minimum upright score was 0.926. Rightward progress was substantially smaller than leftward progress despite identical gain settings.

The [240 observation rows](49zi-body.csv) correspond to seven distinct gait inputs, including controls. Deterministic replay reuses the same trajectory for identical inputs. The repeated successes principally measure decoding across seeds. The controller explicitly assigns greater steering gain to predicted matches. This demonstrates that the model carries usable information, while leaving native action selection, two-source preference, feedback control and reversal unresolved. [Half-strength transfer](49zj-transfer.md) failed.

![Trajectories for both source sides under matched and opposite reward](49zi-paths.png)

The plotted paths use the recorded positions in the initial body frame. Many traces overlap because identical commands give identical trajectories. The stars are evaluation points only. Regenerate with `.venv/bin/python experiments/05_learning/49zi_plot.py`.
