# Does gait phase explain the missed turns?

## What was tested

[A84](phase2-a84.md) found that six of seven delayed losses after extra walking steps occurred with the opposite set of legs scheduled to swing. Those flies also arrived at the turn with different positions, momentum and foot contacts. In A85–A87 the simulator starts each comparison twice from one checkpoint. A88–A90 then ask whether the same mechanism helps a moving fly when the time of each odour change is unknown.

**The phase assigned to the legs affected steering, but the original errors did not simply follow that phase.** Smoothing the switch eliminated all 28 balance losses induced by the abrupt intervention. It rescued four of the six original misses. Switching the other way recreated none of them.

## Same-state experiments

The sample contains 43 reversals from 13 development recordings. Each turn was replayed after both the original A81 walking history and the A83 history with extra steps. Positions, velocities, contacts, simulator integration state and controller state were held fixed within each fork. They can differ between the two histories. Both variants of the experiment used exactly the same checkpoints. Native continuations matched the archived controls, poses and millisecond upright traces within 10⁻⁷.

| Test | Recovered of six | Recreated of six | Both | Balance losses in 86 shifts |
|---|---:|---:|---:|---:|
| [A85 abrupt switch](phase2-a85.md) | 0 | 2 | 0 | 28 |
| [A86 smooth switch](phase2-a86.md) | 4 | 0 | 0 | 0 |
| Required | ≥4 | ≥4 | ≥3 | 0 |

The abrupt switch moved a joint target about 1.36 rad in one 0.1 ms physics tick. A86 blended the old and new joint trajectories over 50 ms of walking, reducing the first tick to less than 0.003 rad. Foot adhesion and swing-correction scheduling used the newly assigned phase in both tests. The contrast isolates the effect of this transition on stability. It does not isolate a steady gait phase from the path used to reach it.

[A87 crossed the two schedules with both histories](phase2-a87.md). Among the nine turns where the original sign differed, only one consistently followed schedule. Two followed prior history. The other six changed in one starting state only. The history contrast was larger in 26 of the 43 turns, including 12 of 15 right turns.

![Matched physical outcomes of every original sign change](phase2-a87-comparison.png)

## Continuous movement

[A88](phase2-a88.md) gave the controller two completed antenna samples to confirm a new dominant side, then up to three windows to switch when walking. It had no access to the cue schedule. This rule switched 101 times. [A89](phase2-a89.md) found that two of three isolated A81 gains also improved in continuous use, but other losses outweighed them. Five of ten losses occurred during turns with no current switch. An earlier intervention can affect a later turn.

[A90](phase2-a90.md) accepted the same requests only on the first walking window after a stop. A rejected request expired immediately. All experimental variants preserve A81 walking and steering commands. Only the scheduled leg motions change.

| Development result | A81 memory | A88 continuous | A90 restart only |
|---|---:|---:|---:|
| Phase changes | 0 | 101 | 30 |
| Upright, pause, advance and recovery | 16/16 | 16/16 | 16/16 |
| Initial turns | 15/16 | 15/16 | 15/16 |
| Left reversals | 55/67 | 57/67 | 55/67 |
| Right reversals | 60/68 | 54/68 | 56/68 |
| Correct reversals | 115/135 | 111/135 | 111/135 |
| Sustained turns | 98/135 | 88/135 | 96/135 |
| Late turns | 41/48 | 40/48 | 38/48 |
| Full physical histories | 4/16 | 3/16 | 2/16 |
| Median speed, mm/s | 10.058 | 8.674 | 9.741 |

Restricting changes to restarts restored much of the speed and improved sustained turning over frequent changes. A90 exchanged eight gains for eight losses against A88. It lost four correct turns overall compared with the unchanged A81 controller. Both continuous variants failed their preregistered criteria.

## Decision

Keep A81 as the experimental reference and leave the simulation defaults unchanged. Neither phase policy improved continuous steering. No general validation claim is supported. The series includes 172 matched intervention pairs and 32 continuous replays, all from existing development recordings.

A useful next experiment would compare the same sensory-triggered movement with the transition applied once versus carried into subsequent turns. Fork at the first qualifying sensory event from the same physical state and follow both trajectories through the next two turns. Measure body rotation, velocity and individual foot contacts before each command. That would test whether a local benefit persists or is lost through later movement, without giving the controller a cue clock.

## Scope and reproducibility

These are paired development tests using recorded neural and sensory input on flat ground. The selected 43 reversals are a subset of the same 135 tested continuously. They are repeated observations from shared histories. The forks use known epoch boundaries for diagnosis. The continuous controller uses hand-set sensory thresholds, with no odour schedule or future information. Motion does not alter the recorded odour. These experiments establish neither learned navigation nor communication.

All individual plans and thresholds were committed before their corresponding runs or analyses. The intervention scripts are in [experiments/06_autonomy](../experiments/06_autonomy/). In the existing analysis environment from the repository root, recompute scores and verify the archived evidence with the following command.

```bash
PYTHONPATH=src OPENBLAS_NUM_THREADS=1 .venv/bin/python -m pytest -q -p no:cacheprovider experiments/06_autonomy/phase_checks.py
```

For physics regeneration use the existing body environment, the local gait parameters and the repository's recorded A57 inputs. Use a separate working copy because reports rewrite the corresponding evidence. Each runner takes a numeric seed. The paired forks use the 13 seeds in A84's opposite group. Continuous histories use 657001 through 657016 inclusive.

| Study | Body runner | Analysis script |
|---|---|---|
| A85 | `phase_fork.py SEED` | `phase_report.py 85` |
| A86 | `phase_fork.py --86 SEED` | `phase_report.py 86` |
| A86 checks and A87 | Existing forks | `phase_history.py`, then `phase_figure.py` |
| A88 | `sensory_phase.py SEED` | `sensory_phase_report.py` |
| A89 | Existing A86 and A88 results | `phase_transfer.py` |
| A90 | `restart_phase.py SEED` | `restart_phase_report.py` |

A stable turn requires the vertical component of body orientation to remain ≥0.8 throughout at 1 ms resolution. A correct reversal requires positive net yaw toward the cue. A sustained turn requires an accumulated angle ≥0.05 rad at each of the last three 50 ms samples. A complete physical history requires every strong turn including the first, balance, advance, pause and recovery. Each study page links to the full tables and archives.

All six new archive and controller checks passed, along with 20 previous checks covering restart transfer, independent histories, calibration pulses, yaw feedback, motor memory, sustained turning and extra steps.
