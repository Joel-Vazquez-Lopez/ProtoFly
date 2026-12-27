# 49zzak · Fresh live taste comparison

## Plan before schedule or simulation

Four new zero-memory histories. Initial target alternates DM1 and DM4, with one switch at episode 7 and one at 8 per initial target. Randomly permute [7,8] separately per target with NumPy default_rng(497000). Withhold sugar at episode 5. Continue to switch +3. Each episode draw one of four layout and presentation combinations uniformly from default_rng(497001) in history order, with layout the high bit and first odour the low bit. Use seed 497101 + 100 × zero-based history + zero-based episode. Freeze schedule before simulation.

Compare the existing MN9 threshold of 30 to bilateral CB0573 (at least one spike on each side during the last 900 ms of physical taste). Each policy learns from its own contacts. Keep all other 49zzw settings fixed. A timeout gives neither policy an update. For identical input traces within a history simulate once and use that physical observation for both policies. If traces differ run both with the same seed. Record both taste counts on every contact. Verify every update, right-reader score within 1e-7, and physical path. Test that the policies agree before any different taste label. No target, switch or delivery flag goes into choice or learning.

Require ≥0.8 minimum upright, all chosen patches reached, no false positives, ≥95% sensitivity and all switch-episode labels correct. For behaviour require ≥10/12 acquisition (episodes 2–4), ≥3/4 omissions, ≥3/4 returns, ≥6/8 late move contacts with ≥1 per history and ≥3/4 per initial reward. Require all these gates, strictly fewer taste errors than MN9 and no decrease in acquisition, returns or late correct choices to advance. If all observations are shared, report no demonstrated advantage. No stay comparison in this pilot. It cannot replace the balanced paired test or show native dopamine learning.

## Results

All behavioural gates passed. Neither taste policy had an advantage. The two labels agreed on 30 sugar and 12 empty contacts, so the two policies shared all 42 physical episodes. The 84 policy rows describe four histories. Every chosen patch was reached. Minimum upright was 0.904. On sugar MN9 ranged from 49 to 141 spikes, left CB0573 from 29 to 46, and right CB0573 from 40 to 54. On empty contacts MN9 ranged from 6 to 16 spikes and both CB0573 cells were silent.

Acquisition was 11/12, omission 4/4, immediate return 4/4 and late move contacts 8/8. Histories 1 and 2 switched at episode 8 and reached the new reward at +2. Histories 3 and 4 switched at episode 7 and reached it at +1. All four stayed correct through +3. The only acquisition miss was history 1 on episode 4. Both taste policies gave identical learning outcomes. Keep MN9. The [stay control](49zzal-stay.md) uses the same four histories.

[Schedule](49zzak-schedule.csv) · [Records](49zzak-results.csv) · [Criteria](49zzak-summary.csv) · [Paths](49zzak-paths.csv) · [Replay](49zzak-replay.npz). Policy 0 is MN9 and 1 is CB0573. History IDs in files begin at zero. Use the existing 49zzw environment and calibrations.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --live-taste
done
.venv/bin/python "$D/49zzak_live.py"
```
