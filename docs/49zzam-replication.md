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

## Results

**Failed one gate.** All eight histories had at least one successful late pair. The combined score reached 12/16, but histories initially rewarded on DM1 scored 5/8 against a required 6/8. Those initially rewarded on DM4 scored 7/8. Initial reward groups include both move and stay branches. They do not identify which odour was missed. Defer the second switch.

| Measure | Observed |
|---|---:|
| Acquisition | 21/24 |
| Omission | 6/8 |
| Immediate return | 7/8 (DM1 3/4, DM4 4/4) |
| Last before switch | 7/8 |
| Taste | 114/116, 16/16 at fork |
| Chosen patch reached | 116/116 |
| Minimum upright | 0.909 |

Fork equivalence, score, trace and path audits passed. On episodes 2–6 DM1 scored 10/10 left and 4/10 right (3/5 right first, 1/5 right second). DM4 scored 5/5 in all four cells. These are repeated decisions across eight histories. The side pattern requires matched verification.

Both taste errors followed correct sugar contacts at offset +1. History 5 stay produced 24 MN9 spikes and missed its next choice. History 7 move produced 28 and made both late choices correctly. See [the intervention](49zzan-taste.md).

[Episodes](49zzam-results.csv) · [Pairs](49zzam-pairs.csv) · [Histories](49zzam-summary.csv) · [Physical paths](49zzam-traces.csv) · [Replay](49zzam-replay.npz)
