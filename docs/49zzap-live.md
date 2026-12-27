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

## Results

**Retain MN9. Neither policy passed.** The 232 policy records used 129 physical episodes over eight histories. Only history 5 diverged, after a rewarded episode 2 contact produced MN9 count 27 and bilateral counts 29 and 40. The policies then had separate memory states. All scores, paths, fork equivalence and updates verified. Minimum upright was 0.909 and all choices reached the selected patch.

| Gate | MN9 | CB0573 |
|---|---:|---:|
| Taste (false positives) | 115/116 (0) | 116/116 (0) |
| Fork taste | 16/16 | 16/16 |
| Acquisition | 20/24 | 19/24 |
| Empty encounter | 7/8 | 6/8 |
| Immediate return DM1 / DM4 | 2/4 · 4/4 | 2/4 · 4/4 |
| Last before switch | 7/8 | 7/8 |
| Late pairs by initial DM1 / DM4 | 6/8 · 8/8 | 6/8 · 8/8 |
| Minimum late pairs per history | 1 | 1 |

CB0573 corrected the sole taste miss but lost an acquisition choice and an empty encounter. Both policies missed the DM1 return minimum of three. Histories 5 and 7 failed that return. On episodes 2–6 the original reader scored 10/10 DM1 left and 4/10 right, matching 49zzam. CB0573 gave 9/10 left and 3/10 right. Both gave DM4 10/10 left and 9/10 right. Defer the second switch.

[Records](49zzap-results.csv) · [Paths](49zzap-paths.csv) · [Replay](49zzap-replay.npz) · [Summary](49zzap-summary.csv) · [MN9 pairs](49zzap-pairs-0.csv) · [CB0573 pairs](49zzap-pairs-1.csv). Policy 0 is MN9. Trial indices in paths point to policy record rows. History indices start at zero.
