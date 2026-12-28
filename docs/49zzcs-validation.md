# 49zzcs · Prospective two-spike validation

## Plan before generating schedules

Repeat 49zzco on independent streams 507000 and 507001, neural seeds starting at 507101, preserving the eight empty-memory histories, branch structure and 156 physical trials. Freeze and verify all 92 seeds first. Change only the feedback gate to require at least two CB0573 spikes on each side. The proxy coefficients, update magnitude and all body settings stay fixed. Verify every update against this gate. Require all integrity and behavioural criteria from 49zzco plus zero missed sugar contacts and zero false alarms. Report the old gate on the same recorded contacts separately. Do not count those classifications as an alternative live trajectory.

If the candidate passes but the old rule also makes no errors, call this prospective compatibility only. Evidence of a detection advantage on this sample requires at least one fewer error and no new errors. If behaviour fails, trace the first failure without tuning. No default replacement. If all gates pass, turn to native reinforcement and identify the remaining dependence on manually specified circuitry.

## Results

All integrity, behavioural and taste gates passed on eight fresh histories. The original one-spike rule also classified all recorded contacts correctly, so the prespecified conclusion is compatibility only. No detector replacement.

Acquisition was 24/24 and final stable contacts were 8/8. All 156 trajectories reached the chosen source. Minimum upright was 0.909. The two-spike rule classified 156/156 contacts correctly including all 24 forks. All eight negative move and omission pairs matched through the next pre-contact decision and path.

| Offset | Move | Omit once | Stay | All three |
|---|---:|---:|---:|---:|
| 0 | 0/8 | 8/8 | 8/8 | 0/8 |
| +1 | 0/8 | 8/8 | 8/8 | 0/8 |
| +2 | 8/8 | 8/8 | 8/8 | 8/8 |
| +3 | 8/8 | 8/8 | 8/8 | 8/8 |

Both initial rewards contributed 8/8 late triples. The withheld contact at zero scores reaching the designated source. The trials use an engineered update, calibrated reader and episode resets. Run both blocks as in [49zzch](49zzch-live.md) using `--two-spike-events` then `.venv/bin/python experiments/05_learning/49zzcs_validation.py`.

[Schedule](49zzcs-schedule.csv) · [Trials](49zzcs-results.csv) · [Triples](49zzcs-triples.csv) · [Paths](49zzcs-paths.csv) · [Replay](49zzcs-replay.npz) · [Native PAM screen](49zzct-pam.md)
