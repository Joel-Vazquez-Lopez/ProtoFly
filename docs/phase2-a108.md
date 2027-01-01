# A108 · Does rightward drift travel with motion or with the configuration left behind?

## Plan before analysis and simulation

Use A107's smooth removal pair, N0 (neutral history) and H0soft (previously steered with the 10 ms transition). Replay the same 16 development histories. Retain all 135 original turns and use all 129 with ≥100 ms of walking for reciprocal swaps. Intervene at two matched times.

* **After transition, primary.** Exchange motion immediately after the first 50 ms of walking. All subsequent steering is zero in both arms. This isolates what maintains rotation once the command is gone.
* **At reversal, sensitivity.** Exchange motion before the first window, even if stopped. Keep each recipient's normal transition. This tests whether early motion has already changed posture by the primary checkpoint.

In each direction replace all generalized velocities, including joint rates, local free-root angular velocity and world translation rotated into the recipient heading. Preserve vertical velocity from the donor. Keep positions, contact geometry, control state, prior targets, balance corrections, adhesion and gait clock with the recipient. Never carry an intervention into another turn. Use each original replay as its own sham. A configuration effect here includes all retained nonvelocity state, not just joint angles. No default changes. At most two low-priority workers.

## Checks and pass criteria

Require equal walking schedules and gait time at each exchange, exact checkpoint restoration, unchanged recipient positions, identity of transferred rates within 1e−7, matching steering inputs, and sham poses, controls and 1 ms up matching A107 within 1e−7. Check the original history between branches. Verify post-window heading against A107. Stop interpretation for mismatches. Require up ≥0.8 for all compared turns.

Measure gross ground impulse as the sum of contact force magnitudes integrated over the first 5 ms after each intervention, normalized by weight × 5 ms. Include adhesion-related contact reactions. Flag an exchange if gross impulse exceeds twice the larger paired sham or twice weight × 5 ms, whichever is larger, or peak gross force exceeds three times the larger paired sham peak or three body weights, whichever is larger. Report both directions. Require ≥90% unflagged pairs at each timing and repeat the decision on pairs unflagged in both directions. Withhold attribution if the clean comparison disagrees, either cue is absent or fewer than 12 histories remain.

Score rightward thorax yaw from the end of the first walking window to the reversal end, pauses included. Label cells by recipient configuration then velocity source. Per turn estimate motion as ((NH−NN)+(HH−HN))/2 and configuration as ((HN−NN)+(HH−NH))/2. Check their sum equals HH−NN. Report simple effects, interaction HH−HN−NH+NN, paired configuration minus motion, and medians with 95% percentile intervals from 10,000 whole-history resamples (seed 708000).

For a recurring contribution require ≥0.05 rad median, positive medians on both cue sides and in ≥75% of histories. Use symmetric thresholds for negative effects and interaction. Call one source larger only if both its positive contribution and the paired difference in its favour pass on all and clean pairs. Require agreement at both timings for a general conclusion. Otherwise distinguish the two timings. No claim about learned behaviour or fresh validation.

## Results

**The rightward drift stayed with the recipient's configuration at both swap times.** After steering ended, the previously steered fly turned a median 12.49° right with its own velocities and 11.92° with velocities from the neutral replay. Giving its velocities to the neutral fly shifted that fly's median from 1.42° to 1.67° right. These four medians describe the individual conditions. The paired estimates below compare outcomes within each turn.

![Paired rotation effects at each velocity swap time](phase2-a108-comparison.png)

| Median paired effect on later rightward rotation | At reversal | After 50 ms walking |
|---|---:|---:|
| Retained configuration | +9.52° (7.87 to 11.92) | +8.77° (7.23 to 12.14) |
| Transferred motion | −0.40° (−0.79 to −0.13) | +0.14° (−0.08 to 0.34) |
| Configuration minus motion | +10.31° (8.96 to 12.53) | +8.56° (7.27 to 10.49) |
| Interaction | 0.00° (−0.11 to 0.00) | +0.09° (−0.48 to 0.46) |

Parentheses give 95% whole-history bootstrap intervals. The configuration effect was positive in 15/16 histories at each timing. After steering ended it was +14.65° on left cues and +6.03° on right cues. At reversal those values were +15.44° and +6.49°. Both the configuration effect and its advantage over motion passed the registered criteria. Neither motion nor interaction reached the 0.05 rad (2.86°) threshold. The small early motion effect pointed left, so it cannot explain the large rightward rotation.

### Verification and scope

All 135 reference turns reproduced. Six had less than 100 ms of walking and contributed only to the reference checks. For each of 129 eligible turns we exchanged motion both ways at two times, giving 516 swaps. All matched gait time, preserved recipient positions and passed the velocity, input and trajectory checks. No exchange crossed the registered gross contact impulse or peak force limits. All-pair and impact-screened results coincide. The minimum upright measure was 0.838, above 0.8.

The post-transition test is the clearest comparison because no further steering is delivered. Changing velocities did little to the median drift. It remains possible that earlier movement created the configuration responsible. The retained state includes joint positions, body orientation, foot placement and contact, previous actuator targets, solver state and active balance corrections. These tests cannot assign the effect to any single component. A useful next test would hold the body fixed at each checkpoint and isolate the contribution of pending balance corrections and held joint targets. No controller change or independent behavioural validation was made.

[Decisions](phase2-a108-gates.csv) · [Effects by cue and uncertainty](phase2-a108-stats.csv) · [History medians](phase2-a108-histories.csv) · [Per turn](phase2-a108-turns.csv) · [References](phase2-a108-shams.csv) · [Impact summary](phase2-a108-impacts.csv) · [Each exchange](phase2-a108-forces.csv)

## Reading the comparison

Each matched turn has four outcomes at each timing. The first letter names the recipient. The second names the source of the velocities.

| Cell | Retained state | Velocity source |
|---|---|---|
| NN | Neutral walking history | Own |
| NH | Neutral walking history | Previously steered |
| HN | Previously steered | Neutral walking history |
| HH | Previously steered | Own |

N is the same walk/stop schedule with steering disabled since warmup. H uses the A81 steered history and [A107](phase2-a107.md)'s smooth removal branch. Both histories have the same gait clock. At reversal, H retains its 10 ms steering transition during the first walking window. After that window no steering is sent in any cell. Both swaps are scored over the same subsequent interval.

In the data, configuration_N and configuration_H compare the two configurations while holding the velocity source fixed. Motion_N and motion_H compare velocity sources on a fixed recipient. The interaction measures whether transplanting the same motion has a different effect in each configuration. Effects are calculated within a turn before pooling. Their separate medians need not sum to the median original gap.

Impulse is the sum of magnitudes of individual contact forces, integrated over 50 physics ticks and divided by body weight times 5 ms. Peak is the largest sum on any one tick in units of body weight. These are gross loads including contact reactions to adhesion. The impact check looks for large disturbances relative to native replays. It cannot rule out every consequence of an instantaneous velocity change.

## Reproduction

From the repository root with PYTHONPATH=src, run [motion_cross.py](../experiments/06_autonomy/motion_cross.py) in the body environment for seeds 657001 through 657016. Each seed first records neutral donor motion, then runs the previously steered and neutral branches. Run [motion_cross_report.py](../experiments/06_autonomy/motion_cross_report.py) followed by [motion_cross_figure.py](../experiments/06_autonomy/motion_cross_figure.py) in the analysis environment. Run pytest on [motion_cross_checks.py](../experiments/06_autonomy/motion_cross_checks.py) to verify the committed [physical traces](phase2-a108-body.npz) against A107.
