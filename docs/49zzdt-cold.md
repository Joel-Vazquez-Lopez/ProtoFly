# 49zzdt · Persistence after full refractory restoration versus cold initialization

## Plan before recording

Repeat each of the 16 approaches under the 49zzds no-walk-restored protocol, additionally restoring BPN refractory periods at contact. Verify all cells at the network default of 2.2 ms, all five Poisson groups at zero, unchanged original approach and pre-contact events, identical poses and contacts. Continue at the contact pose for 3 seconds total without new inputs or memory updates. Report exact whole-brain spike agreement in the first second against no-walk-restored, and count changes separately. Record the last spike per group and counts in 100 ms bins.

For each matched history also start from the saved initial state at rest with the same learned trace applied and all Poisson sources zero, every cell at default refractory, v = −52 mV and g = 0. Check the same rules over 3 seconds, requiring no spikes whatsoever. A cold trial is an integrity control, not an independent training history.

Require each leading cell to maintain at least half the baseline in both 500–1000 ms and 2500–3000 ms for ≥7/8 histories and ≥3/4 per initial reward separately per cohort. Declare BPN refractory dependence only if restoration cuts counts below half of 49zzds no-walk-restored in ≥7/8 and ≥3/4 per initial reward per cohort in the first tested window. Require no late olfactory or BPN spikes to attribute maintenance to other cells. If activity persists, locate a recurrent set that remains active after all inputs stop. If it decays, quantify time to disappearance. This does not distinguish an activity attractor from an extended transient.

## Results

All 16 cold starts produced zero spikes over 3 s. All 16 stimulated histories maintained each leader above the persistence threshold in both tested windows with zero external Poisson rates and every refractory period restored. In the first second, 15/16 entire spike trains matched 49zzds exactly. No leading cell lost half its matched count. The last olfactory and BPN spikes occurred 2.0 and 1.3 ms after withdrawal, respectively. Neither group fired later. Both CB0573 detectors stayed silent.

| Group | bp before / 0.5–1 s / 2.5–3 s | bs before / 0.5–1 s / 2.5–3 s |
|---|---:|---:|
| Four leaders | 2,024 / 1,782 / 1,836 | 2,027 / 1,836 / 1,779 |
| Eight PAM targets | 338 / 313 / 365 | 325 / 325 / 300 |
| Approach component | 413,441 / 271,634 / 271,070 | 409,433 / 281,868 / 273,996 |
| Whole brain | 1,138,570 / 648,500 / 646,115 | 1,137,022 / 681,636 / 662,103 |

The prior stimulation distinguishes the trajectories. The test does not identify which input initiated firing or establish that activity continues indefinitely. Run the two cohort commands as in 49zzds with `--odour-drive cold`, then `PYTHONPATH=src .venv/bin/python experiments/05_learning/49zzdt_cold.py`.

[Controls](49zzdt-controls.csv) · [Bins](49zzdt-bins.csv) · [Summary](49zzdt-summary.csv) · [Recurrent set](49zzdu-latecore.md)
