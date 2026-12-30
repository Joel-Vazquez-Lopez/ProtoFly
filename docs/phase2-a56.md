# A56 · Does the walking gate suppress usable turns?

## Plan before analysis or simulation

Reuse all 16 A55 neural histories with frozen A54 sensory steering. This is a development comparison. Separate the five known missed reversals into no walking, partial walking and continuous walking. Report DNg100 counts, maximum, windows with ≥4 spikes, raw target and signed body yaw. Check all 40 reversals against A55. If there are spikes but no 4-spike start, distinguish sparse drive from sustained subthreshold drive by counting adjacent windows both ≥2. Also compare air and strong spike rates. These measurements do not identify a cellular cause.

For each of the five missed reversals replay the exact prefix then set walking on only in that single epoch with all steering unchanged. Require exact prefix agreement within 1e−7, finite poses, sampled up ≥0.8, and unchanged filter outputs. This forced control is diagnostic only. Attribute a mechanical contribution to missing walking on a trial if it restores the correct sign by ≥0.05 rad. Require both zero-walking misses to meet that threshold for a common explanation of those two.

Separately test one hand-set causal walking rule through all 16 complete body histories. Keep the existing start at ≥4 spikes per 50 ms and stop after two successive windows below two. Also permit starting when two successive windows each have ≥2 spikes. The rule receives no cue, turn, reward or timing information. Preserve all A55 steering and mechanics. Verify the walking recurrence independently and compare paired reversals, gains, losses and pauses. At most two low-priority workers.

Require ≥12/16 full A55 physical passes, ≥35/40 correct reversals with ≥80% in each direction and ≥85% mean history accuracy, ≥15/16 correct initial turns, all upright, ≥15/16 each physical pauses, physical recoveries and timely neural restarts after confirmed stops. Require median strong forward speed ≥90% of A55 sensory. Report every miss and margins ≥0.05 rad. No retuning or default change. No claim of closed-loop navigation, learning or communication.

## Results

**The sustained-drive rule passed all 11 criteria on the development panel.** Full physical passes rose from 9 to 13 of 16. Five previously failing histories improved and 655007 regressed. The 40 reversals are repeated observations from the same 16 A55 neural histories. Independent validation remains open.

| Measure | A55 sensory | A56 sustained drive |
|---|---:|---:|
| Initial turns correct | 15/16 | 16/16 |
| Correct reversals | 35/40 | 37/40 |
| Left reversals | 20/22 | 21/22 |
| Right reversals | 15/18 | 16/18 |
| Correct reversals ≥0.05 rad | 31/40 | 35/40 |
| Mean reversal accuracy across histories | 88.54% | 91.67% |
| Median strong speed | 9.56 mm/s | 11.20 mm/s |
| Strong progress | 14/16 | 16/16 |
| Upright | 16/16 | 16/16 |
| Physical pause | 15/16 | 15/16 |
| Final progress | 15/16 | 16/16 |
| Confirmed stop and timely neural restart | 15/16 | 15/16 |

### Why movement mattered

The median combined DNg100 rate was 117.5 spikes/s in pre-cue air and 45.5 during strong cues. Two missed reversals had no walking, two had partial walking and one had continuous walking. In diagnostic body replays holding steering and the preceding state fixed, forcing walking restored both zero-walking turns above the 0.05 rad margin, along with one partial-walking miss. No forced commands were used in the sustained-drive candidate.

| Seed and first window | Original walking | Peak count | Consecutive pairs ≥2 | Original signed yaw | Forced walking | Sustained drive |
|---|---:|---:|---:|---:|---:|---:|
| 655001 · 38 | 2/9 | 2 | 0 | −0.065 | +0.610 | +0.080 |
| 655004 · 34 | 9/11 | 9 | 3 | −0.164 | −0.071 | −0.164 |
| 655011 · 58 | 11/11 | 4 | 3 | −0.020 | −0.020 | +0.859 |
| 655015 · 35 | 0/12 | 2 | 2 | −0.108 | +0.190 | +0.075 |
| 655015 · 47 | 0/8 | 2 | 0 | −0.219 | +0.232 | +0.030 |

Yaw is in radians, positive in the requested direction. The sustained-drive rule uses the full history, so earlier changes in gait and pose can alter later turns. In 655015 the first missed cue contained eight forward spikes but no four-spike window. The new rule produced six walking windows. The next cue contained just two spikes total and still had no walking command. Its small positive rotation counts under the frozen sign criterion but cannot establish active steering. The other small success was 655002 (+0.009 rad).

### Remaining failures

Four previously missed reversals gained the correct sign and two previously correct ones lost it. Seed 655004 retained its incorrect right turn and missed both pause criteria. Its aggregate neural target opposed the requested turn. New misses were 655006 (left, −0.028 rad) and 655007 (right, −0.006 rad). All 15 confirmed neural stops restarted within 100–450 ms.

The additional two-window start threshold is hand-set. This test establishes a contribution from walking availability under matched replay. It does not show why firing falls, establish autonomous approach or test cooperation. Keep production defaults unchanged pending fresh validation.

### Verification

All 21 body replays completed. Time, steering, prefixes and independent walking and yaw checks passed. Six tests passed across coordination_checks.py, irregular_checks.py and reversal_gate_checks.py. With PYTHONPATH=src run experiments/06_autonomy/coordination.py under .venv-body/bin/python once per seed 655001–655016. Existing CSVs are skipped. Run coordination_report.py and pytest on coordination_checks.py with .venv/bin/python.

[Histories](phase2-a56-histories.csv) · [All strong epochs](phase2-a56-epochs.csv) · [Diagnostic controls](phase2-a56-forced.csv) · [Pass criteria](phase2-a56-gates.csv) · [Body poses](phase2-a56-body.npz)
