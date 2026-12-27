# 49zzam · Independent balanced replication

## Plan before scheduling or simulation

The four 49zzak histories passed the 49zzal comparison after the move outcomes were known. Repeat the full eight-history [49zzw protocol](49zzw-balanced.md) with both branches specified up front. Use identical code for the schedule with timing stream 498000, sensory stream 498001 and first neural seed 498101 instead of 495000, 495001 and 495101. Freeze and verify the resulting 84-seed schedule against all preceding live histories before simulation. Keep the existing MN9 rule, decay 0.6, gain 4, right MBON reader and all body settings. Start each history at zero. Record both arms through +3 including original controls, spike counts and paths. Do not select or replace seeds.

Require exact fork equivalence, update reconstruction, path checks, score error ≤1e-7, minimum upright ≥0.8, ≥90% taste accuracy with all 16 fork outcomes correct, ≥20/24 acquisition, ≥6/8 omissions, ≥6/8 returns including ≥3/4 per initial reward, ≥6/8 last pre-switch contacts and ≥12/16 jointly correct late pairs including ≥6/8 per initial reward and ≥1 per history. All gates are required. Report early odour errors by side and slot separately from late results. Do not pool successive cohorts to override failures.

If passed, plan a second hidden change on the new moving branches without resetting memory. If failed, diagnose the first failed gate with matched controls. In either case keep native PAM recruitment and removal of the supervised choice rule open. This test evaluates the engineered controller only.

## Reproduction

The [frozen manifest](49zzam-schedule.csv) has 84 distinct seeds. Timing draws placed histories 1–4 at switch 7 and 5–8 at switch 8. Keep the draw. Each initial odour still has two histories per timing. Use the same environment as 49zzw. Workers resume at completed histories. Score only after all eight archives exist.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --replicate
done
.venv/bin/python "$D/49zzam_replication.py"
```
