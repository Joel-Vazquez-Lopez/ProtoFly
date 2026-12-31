# ProtoFly · Restart stability, pauses and steering

**The flies paused more reliably on new recordings. They still missed too many turns to complete the task.** A selective steering change prevented the known restart fall. On fresh histories both controllers stayed upright and the new rule improved clean pauses from 12 to 16. Both got 105/133 reversals right and neither completed a full history. On development recordings, retaining a brief motor burst helped sustained turns, while adding a walking step cost seven correct reversals.

The series includes 16 fresh recurrent recordings, 161 full body replays including one reproduction, and 18 short mechanical probes. Repeated replays of a recording are paired comparisons. They are not independent animals.

This report covers A67–A84. Each study has its own committed plan, criteria, evidence and limitations. The independent panel uses previously unseen recurrent brain recordings. The body replays use flat ground. In odour tests the bilateral stimulus is prescribed. A fly's motion cannot change the recorded odour signal. This series tests coordination before closed-loop navigation, learning or collaboration.

## What changed in the controller?

1. **A longer sensory memory controls pauses.** A71 keeps the existing A56 forward state running. On sustained bilateral input it uses up to eight 50 ms samples of left-right contrast. Low mean contrast suppresses walking. Clear direction or loss of activity releases suppression. There is no forced restart, clock for cue changes or access to the intended turn. The rule only suppresses existing motor commands.
2. **Selective steering interpolation protects restarts.** At a restart, A72 checks whether the filtered turn differs by more than 0.40 from the last applied turn and its magnitude exceeds 0.60. Only then does the fly take 50 ms instead of 10 ms to reach the new steering demand. The neural signal and final steering value stay fixed. Both changes use hand-set thresholds and leave the default controller unchanged.

## Why these changes?

[The A66 trace](phase2-a66.md) showed that two feet left the ground as the body rose. [A67](phase2-a67.md) tested whether too few other legs supported the body. The proposed warning missed the known fall and flagged 156 of 169 stable restarts. Two legs were carrying load before the critical swing. A simple count of supporting feet was a poor trigger.

[A68](phase2-a68.md) separately softened foot release and steering at every restart. Softening grip lost another fly. Smoothing steering kept all 16 upright but gave up three correct reversals. [A69](phase2-a69.md) found that the steering jump at the problem restart was 0.653. A change over 0.40 was also common during successful restarts, motivating a second check on turn magnitude.

A69 also found that brief walking commands accounted for over 97% of displacement in each of the three upright pause failures. [A70](phase2-a70.md) tried a short vote over sensory samples, reaching 13/16 clean command pauses. [A71](phase2-a71.md) used longer memory and reached 16/16 clean pauses and 15/16 timely command sequences. Five of 1,059 strong-odour walking samples were suppressed on the development panel.

## Development evidence

| Condition | Upright | Upright pauses | Correct reversals | Full physical passes |
|---|---:|---:|---:|---:|
| A66 original | 15/16 | 12/16 | 112/135 | 4/16 |
| A68 softer grip | 14/16 | 11/16 | 109/135 | 3/16 |
| A68 slower steering at all restarts | 16/16 | 12/16 | 109/135 | 1/16 |
| A72 pause only | 15/16 | 15/16 | 112/135 | 4/16 |
| A72 pause and selective steering | 16/16 | 16/16 | 113/135 | 1/16 |

[A72](phase2-a72.md) met all ten mechanical criteria. That is a development result. Only one recording had every strong turn correct while also meeting all physical requirements. The guard changed 24 of 181 restarts. Four reversals improved and three worsened compared with pause alone. This is a small net change with real losses elsewhere.

![Two restart ramps and the resulting orientation](phase2-a72-restart.png)

[A77](phase2-a77.md) checked how much of the rescue came from this one ramp. Both trajectories matched exactly before 1550 ms in 657014. Minimum vertical up over the next 100 ms improved from −0.810 to 0.921. The same change improved only six of the other 13 first-use cases. The guard can prevent this particular fall, but usually does not raise the minimum upright score.

## Why turning remains difficult

[A73](phase2-a73.md) attributed 11 of 22 guard misses to negative body yaw despite a positive signed sum of filtered walking commands. All 11 were left turns. The other failures included five wrong motor signs, two filtered sign errors, three failures of overlap between walking and steering and one completely idle epoch. A moving average over three motor samples made the sign counts worse and was dropped.

[A76](phase2-a76.md) split those eleven left turns further. Six produced nonpositive net yaw even during supportive walking. In five, opposing command windows outweighed supportive yaw. Six of eight populated gait-phase and steering-strength groups showed a lower median response for left turns. These are associations. The analysis uses the last filtered turn in each 50 ms window and does not resolve every within-window steering change.

## Scope of the independent test

The [A74 input plan](phase2-a74.md) fixes seeds 674001–674016. The [A75 comparison](phase2-a75.md) locks the selective guard plus A71 pause rule before the first new recording. Original and candidate use the same recorded spikes in each pair. The connectome, two initialization pairings and distribution of odour changes are reused. The comparison tests generalization to new histories drawn in the same way, without testing a different species, environment or sensing system.

One full physical pass requires correct initial orientation and all strong reversals in the history, remaining upright, advancing during strong input, pausing during weak input and recovering progress. Timely command sequences are scored separately. A slight signed turn counts as correct in the primary metric. The error audit also counts small positive turns below 0.05 rad. The aggregate thresholds do not guarantee reliable complete behaviour.

## What held up on new histories?

All sixteen new 12-second recordings completed. The paired comparison used all 32 body replays. Every 50 ms of sensor input came from a recorded recurrent simulation. Each history had between eight and eleven strong epochs with noisy bilateral input, followed by weak cues and clean air. The two conditions shared the same inputs and started from reset.

| Fresh A75 outcome | A66 original | A71 + A72 | Primary requirement |
|---|---:|---:|---:|
| Upright at 1 ms | 16/16 | 16/16 | 16 |
| Upright pauses | 12/16 | 16/16 | ≥15 |
| Timely walking, pause and restart | 12/16 | 16/16 | ≥15 |
| Strong advances | 16/16 | 16/16 | ≥15 |
| Physical recoveries | 15/16 | 15/16 | ≥15 |
| Initial directions | 15/16 | 15/16 | ≥15 |
| Left reversals | 56/68 | 56/68 | ≥80% |
| Right reversals | 49/65 | 49/65 | ≥80% |
| All reversals | 105/133 | 105/133 | ≥87.5% and no regression |
| Mean accuracy per history | 78.36% | 78.36% | ≥85% |
| Last three reversals | 40/48 | 40/48 | ≥36 |
| Median speed, mm/s | 10.318 | 10.336 | ≥90% of original |
| Full physical passes | 0/16 | 0/16 | ≥12 |

**The primary test failed.** The candidate passed 10 of 14 primary criteria and eight of ten mechanical criteria. It missed right turns, pooled and mean reversal accuracy, and complete histories. In 674007 the fly missed physical recovery in both conditions. In 674016 it got every reversal right after starting in the wrong direction.

The selective ramp applied at 17 of 185 candidate restarts. The original had 189 restarts. Yaw changed by more than 10⁻⁸ rad in 58 of 149 strong epochs including initial directions. Every reversal sign stayed the same. The dots for reversal accuracy coincide below. A paired bootstrap of 10,000 resampled histories gave a difference of zero with both 95% limits at zero. This follows directly from every observed pair tying. It gives no assurance of equivalence or fall protection on future histories. No control fly fell on this panel.

![Paired fresh histories](phase2-a75-comparison.png)

[The A78 audit](phase2-a78.md) found the candidate removed eleven walking windows in the last half-second of weak cues. Walking counts in the one-second windows before cues and after offset remained 299 and 238. There were no command changes in silent receptor windows. This supports a selective effect on pausing. The flies still require initial artificial drive and the rule is hand-set.

Both arms missed the same 28 reversals. In two the fly never walked. Five first failed at the motor target, four at the steering filter, seven where walking and steering overlapped, and ten at physical yaw. The last category fell below the predicted half of all errors. Eight of these ten were left turns. In eight of ten cases, yaw during windows with supportive commands was positive but other windows outweighed it. A further six correct turns in each arm were under 0.05 rad.

## Does the body struggle to turn left?

[The A79 matched pulses](phase2-a79.md) removed the brain and held walking constant. A straight command produced rightward drift of 0.147 and 0.165 rad over half a second at two gait phases. That was enough to cancel both weak left inputs. After subtracting the matched straight trajectory, steering had the expected sign on all eight probes per side. The adjusted response was larger on the left in all eight pairs. Only one pair met the symmetry criterion. Direction, initial drift and gait phase must be considered together. These deterministic pulses do not establish the cause of every missed turn.

## Development tests after the guard

[A80](phase2-a80.md) used the last 100 ms of body rotation to strengthen an ongoing turn only when the body had failed to follow it. A matched comparison strengthened every eligible turn. Neither rule altered the underlying neural recording, walking commands or stored steering filter.

[A81](phase2-a81.md) used two consecutive clear sensory samples to veto a conflicting motor burst. A second version also retained an earlier compatible burst for up to 150 ms, decaying to 75% each sample. Veto alone gained four correct command signs and fell short of the five required for body testing. Retention gained one left and four right with no losses, taking command signs from 112 to 117 of 135. Initial command directions stayed at 14/16. The decoder uses a hand-set mapping between sensory side and compatible motor output. Its success would not establish learned odour preference.

The A80 feedback rule triggered in 145 of 2,306 eligible windows. It reached 110 correct reversals against 108 with unconditional boost and 113 with the guard. Both A80 arms retained 16 upright histories but lost one initial direction on aggregate. The feedback gain over unconditional boost was two, below the required three. It also cost four correct right turns compared with the guard. Increasing steering strength on this evidence did not solve the problem.

[A82](phase2-a82.md) checks whether an apparently correct turn persists. It requires the accumulated heading change to remain at or above 0.05 rad in the last three 50 ms samples of the reversal. A positive final angle alone can include a last-moment correction or a nearly stationary body.

[A83](phase2-a83.md) tests whether the fly can take one additional 50 ms walking step when a compatible motor burst coincides with a stop. The extension requires two recent clear samples on the same side. It cannot extend itself. On the recorded commands all 50 additions were under strong odour, increasing walking by 4.74% there. Two more right reversals had positive steering drive while walking, and one more initial direction was correct. No change occurred during silent input.

## Physical outcomes of the steering tests

| Development rule | Left of 67 | Right of 68 | Correct of 135 | ≥0.05 rad | Sustained | Late of 48 | Full of 16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A72 guard | 54 | 59 | 113 | 102 | 92 | 38 | 1 |
| A80 unconditional boost | 57 | 51 | 108 | 100 | 87 | 35 | 2 |
| A80 rotation feedback | 55 | 55 | 110 | 103 | 92 | 37 | 1 |
| A81 motor memory | 55 | 60 | 115 | 108 | 98 | 41 | 4 |

All four conditions kept all 16 flies upright. Memory met every mechanical criterion and reached four full histories (657006, 657009, 657010 and 657016). It fell three short of the A81 target of 118 correct turns. Its apparent gain of two hides five gains and three losses.

For sustained turns memory gained nine and lost three against guard. Five histories improved, one worsened and ten tied. The mean paired gain was 4.33 percentage points with a 95% resampled interval from −0.27 to +9.20 points. Only memory met the A82 consistency rule. The interval includes zero and the same histories informed development. This result warrants a separate test on unseen inputs.

![Correct, larger and sustained turns separated by direction](phase2-a82-turns.png)

## Why an extra step backfired

A83 gained four correct physical turns and lost eleven. The total fell from 115 to 108 of 135, with all seven net losses on the right. Left remained at 55/67. Right fell to 53/68. Both reversals that improved on the command screen already had correct physical signs. The extra step raised speed to 10.547 mm/s and maintained all 16 upright pauses, advances and recoveries. It reduced full passes to one. This shows why a command sign is an imperfect predictor of body performance.

[A84](phase2-a84.md) tested a possible explanation for the delayed effects. One extra 50 ms window advances the 10 Hz gait by half a cycle. Among turns without a current addition, seven previously correct turns became wrong. Six occurred after an odd number of earlier additions had switched the scheduled tripod. The loss rate was 6/39 with the opposite tripod and 1/20 after earlier additions that preserved the scheduled tripod. The opposite group also gained three correct turns. These groups had different prior movements and the denominators are small. Scheduled phase does not identify which feet actually carried load.

## Decision and next test

Keep the A71 pause rule and A72 restart interpolation available as experimental controls. Retain A81 motor memory as the strongest development candidate for sustained steering. Drop the A80 gains and A83 extra step from the proposed controller. All rules are hand-set. No default was promoted.

The next useful experiment would replay identical pre-turn body states with and without a single extra step, measuring the next foot contacts, yaw and balance. That would separate immediate benefits from changes that accumulate across later turns. Independently validate the frozen memory candidate on new recurrent recordings before claiming improvement. Include situations where the control tends to fall, while keeping a separate unbiased sample for the overall failure rate.

The broader goal remains cooperative communication. These tests have no partner, reward learning or live odour field. Before using this mechanism in the two-fly task, test whether the same controller can steer toward rewarded sources when its movement changes what its antennae sense. Otherwise, failures to reach a door could be mistaken for failures to use a partner's information.

## Reproduction and verification

Each numbered study links to its protocol, thresholds and tables above. The A75 controller was fixed in commit `f4ec957` before A74 generation. A80–A84 used the older seeds 657001–657016. The independent panel was never used to fit or rerank these later variants. All interventions here are experimental. The default simulation is unchanged.

From the repository root with the existing analysis environment, run the following in Bash or Zsh to audit the stored recordings and tables. This uses the archived inputs and trajectories without rerunning physics.

```bash
export PYTHONPATH=src
export OPENBLAS_NUM_THREADS=1
.venv/bin/python -m pytest -q -p no:cacheprovider \
  experiments/06_autonomy/{transfer,holdout,pulse,restart_lift,reach,support,touchdown,swing,leg,reflex,stance,noisy,feedback,burst,sustained_turn,extra_step}_checks.py
```

The [experiment directory](../experiments/06_autonomy/) includes the runners. For new physics replays use a clean results directory and the body environment. Existing per-seed outputs are reused. The analysis scripts write to the corresponding files under `docs/`. Use a separate working copy for regeneration.

| Study | Runner in the body environment | Scoring in the analysis environment |
|---|---|---|
| A68 | `handover.py SEED` | `handover_report.py` |
| A72 | `pause_guard.py SEED` | `guard_report.py` |
| A75 | `holdout.py SEED` on A74 archives | `holdout_report.py`, then `holdout_errors.py` |
| A79 | `steering_pulse.py 20`, then `steering_pulse.py 21` | `steering_pulse.py` |
| A80 | `yaw_feedback.py SEED` | `feedback_report.py` |
| A81 | `burst.py SEED` after the `burst.py` screen | `burst_report.py` |
| A82 | Uses archived A72, A80 and A81 poses | `sustained_turn.py`, then `turn_figure.py` |
| A83 | `extra_step.py SEED` after the `extra_step.py` screen | `extra_step.py publish`, then `step_report.py` |
| A84 | Uses paired A81 and A83 archives | `step_phase.py` |

A74 used `independent.py SEED` with the local brain model and inputs. It checks schedules, noisy rates, dimensions, applied event counts per window and pooled receptor counts. The archives do not independently certify every applied input event identity. The paired test uses exactly the same recorded neural activity in each arm. The body environment uses 0.1 ms physics ticks and stores orientation at 1 ms. The command period is 50 ms.

One regression check initially failed because a pandas pivot retained a column-axis name that CSV omits. Clearing that metadata in the paired table fixed the check. No score, stored value, threshold or trial changed.

The 38 checks through A83 passed together. After adding A84, all four walking-extension checks passed, including three repeats and the new gait-offset test. That covers 39 distinct checks. All relative links in the report, study notes, README, recovery index and roadmap resolved locally.
