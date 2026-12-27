# 49zzap · Bilateral taste from the start in independent balanced histories

## Plan before schedule or simulation

Use the full 49zzam balanced schedule generator with base 499000, including eight new zero-memory histories, 84 distinct seeds, omission at episode 5 and both move and stay branches. Check and freeze the schedule before simulation. Compare MN9 ≥30 against at least one CB0573 spike per hemisphere in the final 900 ms. Use each policy from the start, keep the same right reader, updates, steering and stimulation, and maintain separate memories in every branch. Within an episode and arm share a physical observation only for identical pre-contact traces as in 49zzak. Restore each policy's own fork trace before stay. Verify all paths, updates, choices, scores within 1e-7 and exact pre-taste equivalence within each fork. Count timeouts as taste errors and skip the update on them.

Report every 49zzam gate per policy. Require minimum upright ≥0.8, ≥90% taste accuracy, all fork labels correct, acquisition ≥20/24, omission ≥6/8, returns ≥6/8 including ≥3/4 per initial reward, last pre-switch ≥6/8 and jointly correct late pairs ≥12/16 including ≥6/8 per initial reward and ≥1 per history. For replacing MN9 additionally require strictly fewer taste errors, no additional false positives, no loss in acquisition, returns or late pairs, and at least one net gain in returns or late pairs. No advantage if all traces agree. Report errors by side and order without changing the reader. These are eight histories, not independent episodes or independent arms.

If the retained controller passes all behavioural and integrity gates, plan a second hidden change without resetting its memory. Otherwise analyze the first failed gate. Upstream taste detection cannot establish native dopamine reinforcement.

## Reproduction

[Fixed schedule](49zzap-schedule.csv). Use the existing 49zzw environment and calibrations.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --paired-taste
done
.venv/bin/python "$D/49zzap_live.py"
```

Each policy has 116 episode records. A shared physical observation is counted once. The scorer reconstructs both memories and verifies their separate forks. Only score after all eight history archives exist.
