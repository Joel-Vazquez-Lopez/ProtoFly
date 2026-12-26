# 49zl · Does sensory feedback bring the body to a rewarded source?

## Plan before simulation

Keep the 49zk mixed readout, memory and brain settings frozen. This first engineering screen uses the ten existing full and half strength 49zh/49zk seed pairs in numerical order. Do not count these as fresh evidence. Start one continuously simulated NeuroMechFly body at the origin facing forward after warm-up. Place a single source 22 mm away at +55° or −55° in that frame. Test DM1 and DM4, each rewarded and opposite, on each side.

Every 100 ms of motion recompute which antenna is closer from the actual thorax pose and whether the source is within 14 mm. Select that side's full-strength neural sample when near, half strength otherwise. Measurements are quantised. Use cached 900 ms brain responses for the same seed pair throughout a run, equivalent to resetting the brain and reusing its random draws at each sniff. The controller receives only neural predictions and walking windows. It gets no coordinates, true side, range, odour or reward labels. This closes the physical feedback loop with a static neural response table and compressed sampling time. It does not preserve continuous neural state.

Retain 49zi gains 0.8 and 0.2, 100 ms steering filter and walking hysteresis. Cycle through consecutive 50 ms windows from the selected sample. Keep the physics, gait, filter and walking state continuous for 2.4 s, checking contact every 50 ms. End at first entry within 5 mm. This is a geometric assay, with no feeding or stopping claim. Run a yoked open-loop control freezing the initial sensory sample under matched reward, and a blind control forcing low gain under matched reward. Cache only identical physical command sequences after verifying all feedback choices against the recorded poses.

Require matched contact in ≥8/10 per odour × side, mean closest approach at least 3 mm closer than opposite reward and than blind in each condition, and ≥9/10 seed averages closer than opposite. Require ≥0.8 upright throughout and ≥1 sensory-state change before contact in each matched hit. For feedback evidence require ≥2 mm mean advantage over frozen input per condition. Report every arm including failures. These engineering cutoffs and geometry are hand-set. If successful, test two separated sources with counterbalanced reward and side. If steering fails, inspect the paths and specify a revision before retesting. Use new neural draws for confirmation before claiming generalisation.

## Held-out bank plan before generation

Generate ten fresh paired banks with full seeds 490501–510 and half seeds 490601–610, using the unchanged simulator. Record both assignments and baseline for every stimulus. Keep the new outcomes sealed during development. Verify prefixes and apply the 49zh memory and mixed-decoder criteria separately per intensity when unsealed. Report any failures even if physical performance passes. Freeze the final assay and physical thresholds before evaluating on these banks.

## Development outcome and confirmation lock

Passed. In [160 development trials](49zl-dev.csv), all 40 matched approaches entered the patch and all 120 controls missed. Each hit included at least two sensory changes. Mean closest-distance gains over opposite reward were 5.79, 6.48, 14.01 and 13.99 mm for DM1 left, DM4 left, DM1 right and DM4 right. Corresponding frozen-input gains were 7.97, 8.03, 5.30 and 5.28 mm. Minimum upright score was 0.907. All ten seed means improved. The cache evaluated 428 distinct command prefixes. Repeat the identical experiment and thresholds on the reserved banks.

## Reproduction for 49zl–n

From the repository root, use the same local brain, annotation, training and gait inputs as 49zk. Development needs the earlier 49zh and 49zk recordings. For development run the bank, loop, report, choice and choice report commands without `--fresh`. Seed index 0 pairs 490301 with 490401 in development, and 490501 with 490601 in confirmation. Each subsequent index increments both seeds. Side 0 means left, side 1 right. Odour or reward 0 means DM1 and 1 means DM4. Layout is DM1's initial side. In the choice results, first = −1 denotes a timeout. Times are in milliseconds of body motion, distances in millimetres and angles in radians.

```sh
export PYTHONPATH=src
D=experiments/05_learning
for bank in near far; do
  .venv/bin/python "$D/49z_trials.py" baseline,local_DM1,local_DM4 --downstream --bank "$bank"
done
.venv/bin/python "$D/49zl_bank.py" --fresh
.venv-body/bin/python "$D/49zl_loop.py" --fresh
.venv/bin/python "$D/49zl_report.py" --fresh
.venv-body/bin/python "$D/49zm_choice.py" --fresh
.venv/bin/python "$D/49zm_report.py" --fresh
.venv/bin/python "$D/49zm_plot.py"
for shift in 0 1; do
  .venv-body/bin/python "$D/49zm_choice.py" --shift "$shift"
done
.venv/bin/python "$D/49zn_shift.py"
```

The body scripts retain the pose, sampling decisions, turn commands, walking state and distances at every 50 ms endpoint in local results CSVs. The audits reconstruct sensory, readout, gait and termination decisions from these files before publishing trial summaries. The mechanics are deterministic. On a cache miss the simulator replays any common command prefix and checks that the pose agrees before branching. The number of trials therefore describes sensitivity to response samples and conditions, not independent physics replicates.

## Reserved seeds · 26 December 2026

**Physical gates passed. The half-strength neural match gate failed, so overall confirmation is incomplete.** All prefixes and early windows matched. Near responses gave 51.59% and 51.18% matched MBON reductions for DM1 and DM4, with 20/20 decreases and zero unrewarded loss in each. Far responses gave 49.00% and 38.90%, with 20/20 and 18/20 decreases and 6.99% and 0% unrewarded loss respectively.

Near side and match scores each classified all 80 assignment observations and 40 baselines correctly. Far side scored 80/80 and 39/40. Far match scored 74/80 and 40/40. Left DM4 gave only 7/10 correct switches. All the other combinations had 10/10 and all ten seed averages increased. In the three missed pairs, both assignments were classified backwards. See [49zo](49zo-repeat.md).

[Each matched trial](49zl-fresh.csv) entered the patch after at least one sensory change. Opposite, blind and frozen each had 0/40 contacts. All ten seed averages improved. Minimum upright score was 0.909. There were 497 distinct physical command prefixes.

| Stimulus | Matched mean minimum distance (mm) | Gain over opposite (mm) | Gain over blind (mm) | Gain over frozen (mm) |
|---|---:|---:|---:|---:|
| DM1 L | 4.73 | 5.79 | 5.79 | 7.97 |
| DM1 R | 4.43 | 14.02 | 14.03 | 5.31 |
| DM4 L | 4.67 | 5.06 | 5.85 | 7.38 |
| DM4 R | 4.54 | 13.91 | 13.92 | 5.20 |

The starting distance and bearing fix the approach problem. Contact ends the trial. Distance is sampled every 50 ms, so minimum distance measures how far inside the boundary the fly was at first detected entry. The 100 ms feedback loop can recover from an initially weak turn as a different pose changes the sampled response. The body received no patch coordinates.
