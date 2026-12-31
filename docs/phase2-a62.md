# A62 · Can a swinging foot catch a growing tilt?

## Plan and pass criteria before running

Replay all 16 A57 histories (657001–657016, 12 s each) with unchanged A56 walking, A54 steering and A59 Blend transitions. Run three arms from identical resets. Require unchanged Blend poses and millisecond up to match A59 within 1e−7. Compare a direction-aware rule with the same placement rule triggered by tilt alone. These are engineering hypotheses using simulated proprioception on a reused panel. No learning, schedule access, gait retuning, external support or default changes. Use two low-priority workers at most.

Sample thorax up and leg contact every millisecond. Use the horizontal projection of thorax up as the lean direction. For upright bodies with horizontal lean magnitude ≥0.15, label a fall in vertical up of ≥0.002 over the preceding 5 ms as tipping, a rise of ≥0.002 as recovering, otherwise uncertain. Test persistence on untreated Blend walking samples before first loss, with another 5 ms of walking available. Require ≥60% correct signs separately for tipping and recovery over the next 5 ms, including ties as errors, and ≥100 examples of each. Overlapping samples describe short-term dynamics only.

At 20 ms into each 40 ms swing, request a 0.10 mm horizontal shift toward lean for airborne legs if tipping (tilt-only arm ignores the trend). Use the distal tarsus position Jacobian, damped least squares with damping 0.2 and a 0.08 rad cap per joint. Ramp the offset in over 5 ms and out over the final 5 ms using smoothstep. Cancel on detected ground contact. No offsets during stance. Preserve adhesion, freeze stops, keep phase and neural commands identical. No future measurements enter the controller.

Measure the first leg-ground contact after the decision through 10 ms after scheduled stance onset. Compare contact centroid relative to thorax in yaw-aligned coordinates against Blend at the same seed, leg and swing, projected onto the decision lean in body coordinates. Use pairs airborne at decision with both landings observed before first loss in both arms. Require ≥50 paired direction-aware attempts across ≥8 histories, median shift ≥0.01 mm and >50% positive. Report missed contacts and coverage. Later swings can include accumulated differences.

Use A61's ten physical gates per intervention. Require 16/16 upright at 1 ms, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% each direction, ≥36/48 late turns and ≥90% of A56 median speed. Report A57 separately. Require 657014 and 657001 upright for the paired rescue. Claim a trend-specific advantage only if prediction, placement and all ten gates pass with more upright histories and no fewer reversals than tilt alone. Verify stops, time, phase, steering, contact gating and offset bounds. Report failures and stop after A62.

## Results

### Detecting a trend

The 5 ms prediction test passed on unchanged Blend. Tipping continued in 35,387 of 54,083 samples (65.4%). Recovery continued in 15,413 of 21,858 (70.5%). Both exceeded the 60% threshold. This measures the persistence of motion using a hand-written rule. The controller reads thorax orientation directly from simulation. The results do not demonstrate that a neural circuit learned to sense balance.

### Why the original fall persisted

In history 657014 the last swing decision before the fall was at 1580 ms. Vertical up in the trend arm rose from 0.861 at 1575 ms to 0.890 at 1580 ms and 0.896 at 1585 ms. The rule correctly recognised recovery and left all three swinging legs alone. The right hind leg contacted the ground at 1581 ms. Neither left middle nor right front made contact through 1610 ms.

At 1600 ms, when the swing ended, the tipping criterion first became true again. The fly crossed below 0.8 at 1614 ms, as in Blend. The next scheduled mid-swing decision would come too late. Tilt alone did request all three shifts at 1580 ms, with the same pattern of observed contacts and a loss at 1613 ms. This case exposes the gap between predicting 5 ms of motion and placing a foot for support 20 ms later. It cannot establish that a different decision time would prevent the fall.

![Prediction, swing landing displacement and two body replays](phase2-a62-swing.png)

Dashed lines mark 60% prediction, the pooled 0.01 mm placement target and the 0.8 upright threshold. The 657014 panel zooms in on the last decision. The three orientation traces nearly coincide there.

### Did feet land where intended?

**The direction test passed and the displacement test failed.** Of 1,183 paired trend landings spanning all 16 histories, 868 (73.4%) moved toward the lean. The pooled median was 0.00583 mm against a 0.010 mm target. Tilt alone produced 879/1,194 (73.6%) and 0.00592 mm. These comparisons include accumulated trajectory changes. A request for 0.10 mm is a kinematic target before joint limits, damping, contact cancellation and physics.

The trend arm issued 3,542 requests and 2,031 had no recorded touchdown within the window. Tilt alone issued 3,601 with 2,057 missing. The table restricts requests and observed landings to before first loss. Pairing additionally requires an airborne Blend leg at the decision and a valid Blend landing.

| Trend leg | Requests | Observed | Paired | Median toward lean, mm |
|---|---:|---:|---:|---:|
| Left front | 1,001 | 410 | 320 | 0.00095 |
| Left middle | 278 | 58 | 39 | 0.00349 |
| Left hind | 1,001 | 0 | 0 | unavailable |
| Right front | 278 | 263 | 250 | 0.02508 |
| Right middle | 728 | 728 | 549 | 0.01147 |
| Right hind | 253 | 51 | 25 | −0.01078 |

The timing and leg breakdown is exploratory. The right middle leg contacted within 5 ms on 668/728 attempts. The left front contacted after at least 25 ms on 393/410 observed landings. The lack of left hind observations means no contact was sampled within 30 ms of these decisions. It does not imply the leg never contacts the ground. Contacts include any leg segment sampled at 1 ms. The resulting sample strongly favours some legs.

### Physical criteria

| Measure | Blend | Trend | Tilt alone |
|---|---:|---:|---:|
| Upright | 15/16 | 15/16 | 15/16 |
| Correct reversals | 108/135 | 110/135 | 110/135 |
| Late reversals | 37/48 | 39/48 | 39/48 |
| Upright pauses | 12/16 | 12/16 | 12/16 |
| Median speed, mm/s | 10.25 | 10.20 | 10.20 |
| Full physical passes | 3/16 | 3/16 | 3/16 |

Both interventions passed 7/10 mechanical criteria. Both missed left turns (52/67), balance and upright pauses. Right turns reached 58/68. Initial directions, strong advances and physical recoveries each reached 15/16. Speed was 99.6% of A56. Both kept 657001 upright but lost 657014, failing the paired rescue. The historical A57 panel also failed, with 10/16 timely command sequences and 3/16 full passes. Nominal pauses include one inverted fly.

**No trend-specific advantage.** At the scheduled decisions, 3,539 of 3,613 eligible airborne leg opportunities before loss in the trend arm already met the tipping criterion. Only 71 were recovering and three uncertain. This left little separation from tilt alone. Cancelling offsets immediately at detected contact also allowed larger single-step joint command changes (maximum 0.0805 rad trend and 0.0820 tilt versus 0.0214 Blend). The 0.08 cap applies to the added offset only. The rule has not established natural or reliable stabilisation.

A useful next test would measure actual touchdown times over an entire stride for each leg, then test whether posture at touchdown can be anticipated from current motion. No follow-up ran. No defaults changed. These are frozen command replays and cannot establish closed-loop navigation.

### Verification and reproduction

Protocol commit 7a60f4b preceded simulation. The first recordings of 657001 and 657002 observed contacts in walking time, which could skip contacts during a pause. Both histories were repeated in all three arms with observation continuing during the pause. The fix changed 30 first-contact entries across six recordings. Poses, millisecond up and controls were identical in every repeat. The 48 final replays use only corrected recordings. All Blend replays matched A59 within 1e−7. Nine tests across A59–A62 passed. The simulator checks swing phase and lack of detected contact for applied offsets. Tests check stored decision signals, bounds, walking and steering, phase, sampling and reconstructed tables.

With the existing environments and gait weights, set PYTHONPATH=src from the repo root. Run experiments/06_autonomy/swing.py using .venv-body/bin/python once per seed 657001–657016. Completed files are skipped. Use .venv/bin/python for swing_report.py and swing_figure.py in the same folder. Audit the published data with:

```sh
PYTHONPATH=src .venv/bin/python -m pytest -q experiments/06_autonomy/{swing,leg,reflex,stance}_checks.py
```

[Prediction](phase2-a62-prediction.csv) · [Attempts](phase2-a62-placement.csv) · [Timing](phase2-a62-timing.csv) · [Leg coverage](phase2-a62-legs.csv) · [Histories](phase2-a62-histories.csv) · [Turns](phase2-a62-epochs.csv) · [Criteria](phase2-a62-gates.csv)

[Blend](phase2-a62-blend.npz) · [Trend](phase2-a62-trend.npz) · [Tilt alone](phase2-a62-tilt.npz). Archives use A59 poses, up and controls. Event columns are elapsed ms, walking ms, leg index (LF, LM, LH, RF, RM, RH from zero), airborne flag, trend (+1 tipping, −1 recovering, 0 other), action flag, body-frame lean direction xy, first touchdown ms (−1 if absent or already grounded), relative touchdown xy and seven joint offsets in actuator order. Early and late contacts are at most 5 and at least 25 ms after the decision.
