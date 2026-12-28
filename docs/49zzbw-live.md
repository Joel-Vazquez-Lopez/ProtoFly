# 49zzbw · Does subtype-selective feedback improve closed-loop odour learning?

## Plan before scheduling or recording

Use the 49zzap matched policy protocol on eight new balanced histories. Freeze a 49zzw schedule with base 501000 (timing), 501001 (placement), first neural seed 501101. Verify all 84 unique seeds disjoint from earlier published schedules and trials before recording. If any overlap occurs, stop and document before replacing the schedule. Two workers, one per initial reward, checkpoint by completed history. Score only after all eight archives exist.

Use the full 49zzbp 12-cell LB3c panel on rewarded contact and 12-cell LB3d panel on unrewarded contact, each at 100 Hz with matched order. Episode 5 is a no-taste omission at either patch. Retain the bilateral CB0573 >0 per side and MN9 ≥30 rules as separate policies. The environment selects the contact stimulus. Only spikes from the assigned readout determine the sign of the hand-set learning update. Skip timeouts. Keep the existing motor controller, right MBON reader, gain 4 and decay 0.6. Maintain independent policy memories and branch histories from zero. Share a physical observation only on identical pre-contact traces. Verify paths, scores to 1e-7, both updates, exact fork equivalence, and that only the intended receptor panel is driven on each contact. This tests an engineered feedback loop. No direct reward labels for updates and no native PAM claim.

Require all 49zzap gates separately per policy. Minimum upright ≥0.8, ≥90% taste accuracy with all 16 fork outcomes correct, acquisition ≥20/24, omission ≥6/8, returns ≥6/8 including ≥3/4 per initial reward, last pre-switch ≥6/8, jointly correct late pairs ≥12/16 including ≥6/8 per initial reward and ≥1 per history. Require strictly fewer taste errors, no additional false positives, no loss in acquisition, returns or late pairs, and a net gain in returns or late pairs to advance CB0573 to a further replication. Report both policies even if an early gate fails. Separate odour errors by side and slot. If labels pass but behaviour fails, trace errors in the action reader before any tuning. No default policy replacement.

## Reproduction

The [84-seed schedule](49zzbw-schedule.csv) passed the disjointness check before simulation. Each initial reward has two switches at episode 7 and two at episode 8. The 12 active links have a total nominal rate of 1,200 Hz. Stimulus codes are −1 for timeout, 0 for omission, 1 for LB3c and 2 for LB3d. The drive column tracks the total configured rate reaching a connected panel. The off_drive column counts unintended nonzero panel weights. Check the original links are inactive on stimulated contacts. Each block resumes from completed history archives.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
for block in 0 1; do
  nice -n 8 .venv-body/bin/python experiments/05_learning/49zv_taste.py --block "$block" --subtype-live
done
.venv/bin/python experiments/05_learning/49zzbw_live.py
```
