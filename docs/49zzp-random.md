# 49zzp · Unpredictable reward changes across fresh histories

## Plan before schedule generation and simulation

Freeze the 49zzl controller including the right-only MBON coefficients, 4× modulation, 0.6 carry, MN9 threshold 30 and physical controller. No uncertain taste rule. Start four independent zero-memory histories with disjoint neural draws and the same model. Histories 0 and 2 start with DM1, 1 and 3 with DM4. Use NumPy default_rng with seed 492500 to permute switch episodes 7, 8, 9 and 10 across histories. Independently generate layout and first odour with default_rng(492510 + history) and default_rng(492520 + history), respectively, drawing 13 fair bits per stream. Use neural seed 492501 + 100 × history + zero-based episode. Save the manifest before simulation. Withhold sugar once at episode 5 in each history. Timing is hidden from the controller. Layout and order can repeat. The two reward branches within a history are paired, never independent replicates.

At the switch episode S, fork the trace just before sampling. Run both branches from S through S+3, one moving sugar and one retaining it. Only the environment determines sugar after contact. Each branch restarts each episode from the usual brain and physical reset with identical paired seeds. Audit exact equality of the two branches at S through contact (trace, counts, scores, pose, timing and contact). Reconstruct scores within 1e-7 and validate all paths. Require upright ≥0.8, ≥90% taste classifications correct over unique simulated episodes including timeouts as errors, and correct classification at all eight branch contacts.

**Primary endpoint.** At offsets +2 and +3 require both branches to reach their respective intended odours on ≥6/8 pairs, ≥3/4 per initial odour and at least one such pair in every history. Report each history and the first post-switch paired success, including never. A correct choice at S gives no evidence of adaptation.

**Stability.** Require ≥10/12 acquisition contacts on episodes 2–4, ≥3/4 intended contacts during omission and ≥3/4 returns the next episode. Require ≥3/4 histories to reach the original patch on the last pre-switch episode and report every wrong contact before the switch. Score timeouts as misses. Overall pass requires all gates. Report the two branches separately by layout and presentation order. These four histories are a stress test of one fixed circuit and one change per history. No population inference or tuning on the test. If a behavioural gate fails, trace errors upstream with a separately specified diagnostic. If all pass, test a second change.

## Reproduction and safeguards

Use the same Brian2 and FlyGym environment as [49zzl](49zzl-right.md). The [committed manifest](49zzp-schedule.csv) predates the runs. Its generator uses separate random streams for timing, layout and presentation. Histories use one-based labels in the figure and zero-based IDs in the CSVs. By chance DM1-first histories received the later changes (episodes 10 and 9) and DM4-first histories the earlier ones (8 and 7). The two directions cannot isolate an effect of early versus late switches in this sample.

Each worker runs two histories consecutively, resetting accumulated memory and clearing the observation log between them. The 30 shared episodes run once. At the fork both branches start with copies of the same trace and run four episodes each. This yields 62 physical episodes on 46 distinct neural seeds. The controller receives the seed, presentation order and physical layout to generate sensory input. Only the environment accesses the current sugar assignment after walking. The decision function sees the right MBON counts and frozen coefficients. Sample order breaks ties.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --randomized
done
.venv/bin/python "$D/49zzp_report.py"
.venv/bin/python "$D/49zzp_plot.py"
```

The [episode records](49zzp-results.csv) use 0 for DM1, 1 for DM4 and −1 for a missed contact. Layout 0 places DM1 on the left. First identifies the first odour sampled. Offset zero denotes the first reward difference, observed only after the fly has reached a patch. Correct means the scheduled patch was reached, including the deliberate omission. Delivered records actual sugar. A single shared episode before the fork is one observation. [Pair outcomes](49zzp-pairs.csv) show both branches. [Trajectories](49zzp-traces.csv) use history and trial as their joint key. [Replay arrays](49zzp-replay.npz) are in episode-table row order and contain KC counts, side estimates, calibration means and the 30 MBON counts in [model order](49zzb-model.csv).

## Results

**The paired response to moving sugar passed 8/8. The overall test failed on return after omission.** In all four histories the fly went to the old target on the fork episode. Both branches had exactly the same memory, measured counts, scores, physical path and contact time up to that taste. When sugar stayed, the fly kept reaching the original target in all 16 branch episodes. When it moved, the fly reached the new target within one or two further episodes in every history.

![The physical contacts before and after each randomized switch](49zzp-contacts.png)

| History | Initial reward | Switch | Wrong episodes before switch | First paired success | Late pairs |
|---|---|---:|---|---|---:|
| 1 | DM1 | 10 | 1, 6, 9 | 11 (+1) | 2/2 |
| 2 | DM4 | 8 | None | 10 (+2) | 2/2 |
| 3 | DM1 | 9 | 1, 4, 6, 7 | 11 (+2) | 2/2 |
| 4 | DM4 | 7 | 1 | 8 (+1) | 2/2 |

The moving branch missed episodes 10 in history 1, 8 and 9 in history 2, 9 and 10 in history 3, and 7 in history 4. All four fork episodes precede any observation of changed taste. Late contacts were correct in both branches for each of the two late comparisons in every history, giving 4/4 pairs in each direction. These are repeated measurements from four histories, not eight independent experiments.

| Check | Observed | Required | Result |
|---|---:|---:|---|
| Acquisition | 11/12 | ≥10 | Pass |
| Omission | 4/4 | ≥3 | Pass |
| Immediate return | 2/4 | ≥3 | Fail |
| Last contact before switch | 3/4 | ≥3 | Pass |
| Taste | 61/62 | ≥90% | Pass |
| Taste at fork | 8/8 | 8 | Pass |
| Minimum upright | 0.909 | ≥0.8 | Pass |
| Late pairs | 8/8 | ≥6, ≥3 per direction and ≥1 per history | Pass |

The body reached the chosen patch in 62/62 episodes. The sole taste error occurred in the final episode of history 4's moving branch (24 spikes with sugar). It could not affect any subsequent choice. Scores, trace updates and paths passed reconstruction. Both immediate return errors involved DM1. The [upstream audit](49zzq-errors.md) separates wrong choices from trace errors.

| Branch, including fork | DM1 left | DM1 right | DM1 sampled first | DM4 sampled first |
|---|---:|---:|---:|---:|
| Moved | 4/8 | 6/8 | 3/8 | 7/8 |
| Stayed | 8/8 | 8/8 | 8/8 | 8/8 |

The apparent order effect is confounded with time since the move. DM4 came first on six of eight late pairs but only two of eight earlier pairs. This run cannot isolate an order effect. The [second change](49zzs-second.md) was withheld as planned.
