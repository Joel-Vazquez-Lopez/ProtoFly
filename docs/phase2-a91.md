# A91 · What survives after a single phase intervention?

## Plan before analysis and simulation

Use every A88 sensory switch request across all sixteen A57 recordings. At each request independently fork the unmodified A81 simulation before the command. Restore complete MuJoCo data, ongoing foot corrections and controller state for each branch. Compare native walking, one smooth A86 switch that keeps the new phase, and the same switch smoothly returned to native phase on the next walking sample, even after a stop. At the first request per recording also replay continuous A88 switching from that checkpoint. Hold walking and steering commands identical. Cue timing is scoring information only. No new defaults.

Measure the remainder of the current strong turn from the request and each of the next two complete strong turns. Retain requests outside strong turns in the log. Follow each branch to the last available scored end, at least one sample. No padding or replacement for unavailable turns. Record pre-command positions, yaw, upright projection, linear and angular velocity and six tarsal contacts, plus 1 ms balance. Verify exact initial integration and controller state and contacts across branches. Require native poses, walking and up to match A81 and first-request continuous replay to match A88 within 1e−7. Require equal walking, steering and first switched sample between both single interventions. Stop interpretation on a mismatch.

Primary history test uses only later complete turns starting after the return blend finished. Compare returned and native at the same scheduled phase. Require absolute signed-yaw change ≥0.05 rad on at least 20% of eligible turns across at least six distinct recordings, ≥10 eligible histories and no intervening up below 0.8 for a stable carryover signal. Report sign gains and losses and both directions, separated by lag. Compare persistent phase and return on the same turns. A useful single switch must keep all branches upright, improve at least three immediate signs net, and lose no correct turns on aggregate at either later lag. Compare continuous switching with one switch over the first-request subset separately. Do not select a controller from this diagnostic.

At later onsets report paired heading, horizontal velocity, yaw rate, posture and changed tarsal contact differences. These are associations. The intervention changes a movement trajectory and cannot identify the separate causal effect of momentum or an individual leg. Account for repeated observations by reporting per-recording results and unique target epochs. No fresh validation claim. Archive all outcomes.

## Implementation and interpretation

A request starts a new comparison on the original A81 trajectory. Earlier experimental interventions never seed the next comparison. This allows overlapping follow-up windows. The controller receives only its recorded sensor and motor stream. Scoring uses the known odour direction and epochs. The first request of each history also has a branch following all subsequent A88 requests. It can be verified against A88 because there were no earlier requests in that recording.

The **keep** arm blends into the opposite leg schedule over the first 50 ms of walking and retains it. The **return** arm does exactly the same thing, then blends back over the next 50 ms of walking. During a pause it waits for the next walking command. The primary comparison includes only later epochs beginning after both walking samples. At that point the original and returned schedules coincide. The return movement is itself an intervention. Any subsequent difference measures the combined effect of those movements. It cannot be attributed solely to the first switch.

All angles are in radians. A positive signed angle indicates turning toward the requested side. Immediate observations cover only the remaining part of the current epoch. Later observations cover whole epochs. A gain requires a previously nonpositive turn to become positive with continuous balance. A previously positive turn counts as lost if the new angle is nonpositive or the body loses balance. The vertical component of the thorax up vector must remain at least 0.8 from the fork through the scored end at 1 ms resolution.

The archive stores MuJoCo integration state, contacts, prior controller values, poses and controls, 1 ms up, six tarsal contact counts and world-frame thorax velocities before each 50 ms command. Position and velocity differences are horizontal vector norms in mm and mm/s. Heading is wrapped. The angular rate measure is the world-vertical component of thorax angular velocity in rad/s, a proxy for heading rate when tilted. The up difference is a dimensionless orientation measure. A changed foot means its tarsal contact presence changed, regardless of load.

## Results

**The original gait schedule returned before the turn, yet the fly often rotated by a different amount.** The primary test missed its balance requirement. All 101 requests occurred in strong reversals. There were 90 next turns and 79 second turns. One next turn started before the return blend finished (657002, request 37). Removing that one comparison as planned leaves 168 observations of 110 unique target turns in 16 histories.

The returned schedule changed rotation by at least 0.05 rad in **60/168 observations (35.7%)**. Those changes spanned 51 distinct target turns and all 16 recordings. Only four of 168 turn directions changed. Keeping the shifted schedule changed rotation by that much in 135/168 and changed 31 directions. Directly comparing the two interventions, 33 signs differed.

| Eligible later turn | Left ≥0.05 rad difference after return | Right ≥0.05 rad difference after return | Return vs native sign flips | Keep vs native sign flips |
|---|---:|---:|---:|---:|
| Next | 13/41 | 18/48 | 2/89 | 21/89 |
| Second | 15/42 | 14/37 | 2/79 | 10/79 |

![Paired later turns by history and intervention](phase2-a91-carryover.png)

The three size and coverage criteria passed. The one balance exception occurred at request 90 in 657003 in both interventions. The fly recovered within milliseconds, but the up threshold was breached. All 60 large returned-phase changes occurred in comparisons that met the balance requirement. See [A92](phase2-a92.md) for what happened and for velocity measurements in the fly's own frame.

### Does either intervention improve steering?

No. The table counts gains and losses against the native trajectory including the balance requirement, using all available turns. A balance loss earlier in a fork also disqualifies its later turns. Rows are repeated observations and should not be added as independent trials.

| Intervention | Remaining current turn (101) | Next (90) | Second (79) |
|---|---:|---:|---:|
| Keep, gains / losses | 2 / 3 | 7 / 15 | 3 / 7 |
| Return, gains / losses | 2 / 5 | 1 / 2 | 0 / 2 |

On the first request per recording, continuous switching and a single retained switch gave identical signs in all 16 immediate and 16 next turns. In the second turn continuous switching gained one and lost one. All first-request continuous branches stayed upright. They matched the A88 archives. Every native continuation matched A81. Both single interventions matched at the first switched sample. Walking and neural steering commands matched across arms.

**Decision.** Leave the controller unchanged. The trajectory can influence steering after scheduled phase is restored, but the original turn direction usually survives. The persistent switch had the larger cost in later steering. The missing balance criterion prevents a claim of stable carryover under the registered rule.

### Evidence and reproduction

[Criteria](phase2-a91-gates.csv) · [Requests](phase2-a91-requests.csv) · [Every turn](phase2-a91-turns.csv) · [Matched turns](phase2-a91-matched.csv) · [Histories](phase2-a91-histories.csv) · [First requests](phase2-a91-first.csv) · [State summaries](phase2-a91-state.csv) · [Archive](phase2-a91-forks.npz)

From the repository root with PYTHONPATH set to src, run [carryover.py](../experiments/06_autonomy/carryover.py) with one seed at a time from 657001 through 657016 in the body environment. Then run [carryover_report.py](../experiments/06_autonomy/carryover_report.py), [carryover_figure.py](../experiments/06_autonomy/carryover_figure.py) and [relative_motion.py](../experiments/06_autonomy/relative_motion.py) in the analysis environment. Use a separate working copy for regeneration. To check the published results without rerunning physics use the following command.

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -p no:cacheprovider experiments/06_autonomy/carryover_checks.py
```

These are repeated development replays. The fly's motion cannot change the recorded odour signal. This series did not test new histories, reward learning or cooperation.
