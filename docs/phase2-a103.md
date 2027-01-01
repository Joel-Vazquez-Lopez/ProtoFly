# A103 · Where does steering stop translating into a turn?

## Plan and pass criteria before analysis

Reconstruct A81 memory on all 16 A57 development histories without changing any input. At 0.1 ms integrate the filtered turn and the ramped steering passed to gait.action_step. Count no new steering while the joints hold still under a stop command. Separate the first 50 ms of each restart from continuing walking and stops. Report signed steering in command × ms and thorax yaw in radians from 50 ms poses. Use requested direction only for scoring. Keep all 135 reversals.

Verify all walking flags, filter and applied endpoints within 1e−8 against A100, every restart trace against A81 if available, A102 walking sums and A100 yaw within 1e−8. Require exact partition of each turn within that tolerance. Stop interpretation on mismatch.

Test whether the side split persists with integrated steering. Require ≥8/12 left misses with positive sent steering and ≥5/8 right misses with nonpositive sent steering, each across ≥4 histories. Report zero walking separately. For each side flag a recurrent source if it covers ≥half its misses across ≥4 histories. Test ramp sign loss (positive filtered walking integral becomes nonpositive), stop loss (walking yaw positive but total nonpositive), restart loss (continuing yaw positive but walking yaw nonpositive), and opposed walking response (positive sent steering, nonpositive walking yaw). Categories may overlap. Also report first 100 ms versus remaining command and yaw, first 50 ms window with mean sent steering ≥0.1 toward cue, and turns never reaching it. Compare with successful turns. All are descriptive temporal associations. No causal inference, controller changes or fresh validation.

## Results

**The left–right split persisted.** All archived filter endpoints, walking flags, gait steering endpoints, restart traces, yaw changes and partitions passed the checks. The sign of the sum of endpoint samples in [A102](phase2-a102.md) differed from the sign of the integrated delivery on two left misses. After accounting for delivery throughout each 50 ms window, 9/12 left misses still received net left steering across nine histories. On the right 7/8 misses received zero or negative signed steering across seven histories, including one turn without walking.

| Cue and outcome | Positive delivery | Never reached threshold | Median first qualifying window start | Median delivery, command × ms | Median yaw, rad |
|---|---:|---:|---:|---:|---:|
| Left correct | 54/55 | 1 | 100 ms | 250.6 | 0.567 |
| Left miss | 9/12 | 2 | 200 ms | 47.0 | −0.182 |
| Right correct | 48/60 | 8 | 125 ms | 114.5 | 0.314 |
| Right miss | 1/8 | 7 | 100 ms | −63.2 | −0.138 |

First-window medians exclude turns never reaching the threshold. Only one right miss qualified. In the first 100 ms, median signed command was −2.2 on left misses and −50.6 on right misses. For the remainder it was +54.5 and −3.6. Median early yaw was −0.037 and −0.157 rad, then −0.049 and +0.019 rad. Medians need not add.

| During misses | Left | Right |
|---|---:|---:|
| Ramp reversed a positive filter integral or reduced it to zero | 2 | 0 |
| Yaw during stops erased a positive walking turn | 1 | 0 |
| Restart yaw erased positive continuing-walk yaw | 1 | 0 |
| Positive steering but nonpositive walking yaw | 8 | 1 |

Only the last pattern on the left reached its source threshold, across eight histories. The gait received a median of only 47 command × ms on left misses, compared with 251 on successes. Direction alone cannot tell us whether the steering helped. [A104](phase2-a104.md) removes it at matched physical starts.

[Windows](phase2-a103-windows.csv) · [Turns](phase2-a103-turns.csv) · [Group medians](phase2-a103-summary.csv) · [Criteria](phase2-a103-gates.csv) · [Analysis](../experiments/06_autonomy/steering_delivery.py)

Run steering_delivery.py from the repository root with PYTHONPATH=src in the analysis environment. Window times are relative to the reversal. The applied column records the last scalar while stopped, and sent integrates only new steering. The walk state excludes restart windows. Summing walk and restart gives all walking yaw.
