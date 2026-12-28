# 49zzce · Can a reference-based reader close the loop on new histories?

## Plan before scheduling

Use the 49zzbw environment and full LB3c/LB3d panels unchanged. Use CB0573 detection (>0 on both sides) for both policies, with gain 4 and decay 0.6. Compare the original right MBON spike reader (policy 0) and the 49zza all-target fractional drive reader (policy 1) from zero memory. Use the same 49zzw generator at base 502000, placement 502001 and first neural seed 502101. Verify 84 distinct seeds disjoint from all prior schedules and commit before simulation. Include all eight histories, omission and both arms. Run separate physical observations per policy, including when memory is identical. Tie rule is first sample. Never pass reward, position or odour labels into either score. Keep the existing side calibration for updating memory only.

The reference reader uses actual KC counts, modified weights and pre-learning weights on 15,535 existing KC–MBON connections. Verify live weights against the frozen contact matrix and original scaling, and independently reconstruct all scores within 1e-7 from archived counts and traces. Require exact update reconstruction, choice agreement with scores, path audit, identical counts before each fork within policy and identical sniff observations for identical pretrial memories across policies. Check contact stimulus routing. Score only after all eight history archives exist.

Apply all 49zzbw absolute behavioural and taste gates unchanged to each policy. To establish a useful positive control require the reference policy to pass all, with no acquisition or return loss, no increase in taste errors and at least two more jointly correct late pairs than policy 0. Report separately whether either meets absolute criteria. Report first post-switch paired successes and ties separately. If the reference passes, trace its advantage before seeking a spike-only approximation. If it fails, trace the first failed gate. This is a hand-set reference calculation and cannot establish endogenous dopamine or native choice.

## Reproduction

The [84-seed schedule](49zzce-schedule.csv) verified before simulation. Each initial odour has two histories per timing. Run from the repository root with the archived 49zzcb matrix. Both policies use the same CB0573 threshold. The shared flag records matching memory rather than shared execution. Each policy gets its own physical run. Code checks the equality of all sniff counts across matching states.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
for block in 0 1; do
  nice -n 8 .venv-body/bin/python experiments/05_learning/49zv_taste.py --block "$block" --reference-control
done
.venv/bin/python experiments/05_learning/49zzce_control.py
```

## Results

**The reference reader passed every absolute criterion and the comparative gate.** Both policies reached the chosen patch in 116/116 episodes, classified all taste contacts correctly and met the movement threshold. All 232 physical trials passed the routing, memory, score, fork and path audits. The reference reader gained five late pairs. Brian used its internal rates variable when it found a local diagnostic variable with the same name. The diagnostic was subsequently renamed.

| Measure | Spike reader | Reference reader |
|---|---:|---:|
| Minimum upright | 0.9085 | 0.9048 |
| Taste / fork | 116/116 · 16/16 | 116/116 · 16/16 |
| Acquisition | 22/24 | 24/24 |
| Omission choices | 8/8 | 8/8 |
| Return DM1 / DM4 | 3/4 · 4/4 | 4/4 · 4/4 |
| Last before switch | 7/8 | 8/8 |
| First post-switch pairs | 5/8 | 5/8 |
| Late pairs by initial DM1 / DM4 | 4/8 · 7/8 | 8/8 · 8/8 |
| Minimum late pairs per history | 0 | 2 |
| Score ties | 0 | 8 |

Reference ties were the eight zero-memory starts. The spike policy missed the late total, direction and minimum history gates. Episodes 2–6 gave 7/10 right DM1 on spikes and 10/10 on reference. Both policies scored 10/10 on left DM1 and both DM4 sides. Learning was not instantaneous after a switch. Because the reference calculation explicitly compares learned and original weights, this demonstrates an engineered positive control. The [matched-state analysis](49zzcf-advantage.md) checks where the gains arose.

[Records](49zzce-results.csv) · [Paths](49zzce-paths.csv) · [Replay](49zzce-replay.npz) · [Summary](49zzce-summary.csv) · [Spike pairs](49zzce-pairs-0.csv) · [Reference pairs](49zzce-pairs-1.csv).
