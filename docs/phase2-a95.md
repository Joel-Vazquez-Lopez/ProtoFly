# A95 · Does initial turning rate carry steering errors forward?

## Plan before simulation

Use the same 168 A91 pairs, both directions, 16 development recordings, shams and scoring windows as [A93](phase2-a93.md). Match the donor's instantaneous rate of change of the horizontal heading of the thorax forward axis. Differentiate atan2 of that axis using its world angular velocity. Add only a rotation about the world vertical through the recipient thorax centre of mass. Adjust free-root translation to keep that centre's linear velocity fixed. Rotate the angular increment into root coordinates. Do not copy donor pose, tilt, forward speed, leg configuration, joint rates, phase or motor commands. This is a turning-rate test, not a transfer of an entire angular momentum vector or a controller.

Verify complete checkpoint restoration and same-value shams, donor heading-rate agreement and fixed thorax linear velocity and world horizontal angular components within 1e−8, identical positions and internal joint rates, unchanged contact geometry at onset, equal steering and walking, and sham poses and millisecond up against A91 within 1e−7. Use refreshed physics copies for initial velocity measurement. Check the induced velocity at each contacting tarsal point against the vertical rotation crossed with its lever arm, within 1e−8 mm/s. Report how many swaps affect contacting feet, peak point-speed change and contact-free cases. These are instantaneous velocity changes, not integrated slip. Stop interpretation on a failed verification.

## Criteria

Keep A93 thresholds. On the 60 pairs with ≥0.05 rad original difference, require both swaps to close at least half the absolute signed-yaw gap with up ≥0.8 throughout the scored turn in ≥30 pairs across ≥8 recordings. Secondary sensitivity requires ≥20% of all 168 pairs to have at least one stable absolute change ≥0.05 rad, spanning ≥8 recordings. Both tests require zero new balance losses across 336 interventions. Report all one-way effects, sign flips including the four original disagreements, lag, side, prior instability, 50 ms versus endpoint effects and 10,000 paired whole-history bootstrap draws for the reciprocal fraction using A93 indices. Compare with A93 on the same pairs. No trial replacement or controller changes. Use at most two low-priority workers.

## Intervention and interpretation

Each comparison starts with two histories from [A91](phase2-a91.md). The original followed its usual gait. The other briefly changed gait phase and returned to the original schedule before this turn. For each recipient, the altered and sham continuations begin at one checkpoint. Physical poses can differ between the two recipients. The donor provides only a number in rad/s. No trajectory, requested cue side or future movement enters the intervention.

The thorax can tilt, so its vertical angular velocity alone does not generally equal its heading rate. Let **f** be its forward axis and **ω** its world angular velocity. If **u** = **ω** × **f**, heading rate is (fₓuᵧ − fᵧuₓ)/(fₓ² + fᵧ²). Adding a vertical angular velocity increment changes the heading rate by exactly that increment. The free-root translational adjustment holds fixed the velocity of the thorax centre of mass. This operation preserves the recipient's pose and all internal joint rates. It does not fix the instantaneous velocity of every other body segment.

For a point at displacement **r** from that centre, the added velocity is Δ**ω** × **r**. We compare this prediction to point velocities computed from each contacting tarsal body's MuJoCo Jacobian. The unchanged and altered calculations use refreshed copies of the physics state. The live simulator receives the velocity write only. Actual contact forces and later body motion can then differ. Point-speed changes are measured at the instant of intervention and do not establish how far the foot slides.

A reciprocal response requires a stable turn on each recipient and a remaining absolute difference to the donor's original rotation no larger than half the starting gap. A large change in the wrong direction counts toward sensitivity only. All analyses use prior development histories. Several requests can precede one target turn.

## Results

**The initial turning rate did not reproduce the steering differences.** Neither registered test passed. The 168 pairs covered 110 distinct target turns. Zero of 60 large gaps closed by half in both directions. Two closed one way. The history bootstrap gave a reciprocal fraction of zero with both limits zero because every recording had zero successes. This does not rule out effects on other histories.

| Original large gaps | Pairs | Closed on original | Closed on returned | Both |
|---|---:|---:|---:|---:|
| Next left | 13 | 0 | 1 | 0 |
| Next right | 18 | 0 | 0 | 0 |
| Second left | 15 | 0 | 0 | 0 |
| Second right | 14 | 1 | 0 | 0 |

All 336 swaps and their unchanged controls stayed upright through the test, with minimum intervention up 0.856. One returned history had already recovered from the earlier A91 dip. None of the four original sign disagreements changed direction. One other swap changed an original right turn from +0.01248 to −0.00213 rad in 657013, request 82, epoch 7. No incorrect turn became correct.

### Effect sizes and contacts

Five of 168 pairs (2.98%) in five recordings had a stable effect of at least 0.05 rad, below 20% and eight recordings required. All emerged after 50 ms. Three were right turns on original histories (two next and one second) and two were left turns on returned histories (one at each lag). The largest change was 0.233 rad in 657014, request 62, epoch 5. Rotation remained toward the cue. The median absolute effect rose from 0.000078 rad at 50 ms to 0.000537 rad at the endpoint.

![A95 rotation and A93 translation effects](phase2-a95-comparison.png)

Rotation had a larger endpoint effect than translation in 124/336 matched interventions. The median effect was smaller than the 0.001878 rad observed with translation. Both interventions failed the reciprocal criterion. A large individual response need not move toward the donor outcome.

The imposed heading-rate difference had a median magnitude of 0.200 rad/s and maximum of 6.633 rad/s. All interventions began with contacting tarsi. Three feet touched in 101 cases, four in 196 and five in 39. The predicted point-velocity change matched the Jacobian calculation in every case. The largest change per intervention had a median of 0.363 mm/s and maximum of 13.073 mm/s. All were nonzero numerically, with 330 above the 10⁻⁸ mm/s verification tolerance. These changes are part of the rotational intervention.

### Evidence and reproduction

All A95 starting integration states, contacts, prior controller values and untouched joint positions and velocities matched A93 exactly. The sham controls reproduced A91. See [A96](phase2-a96.md) and [A97](phase2-a97.md) for the subsequent exploratory leg comparison. The default controller is unchanged.

[Criteria](phase2-a95-gates.csv) · [Interventions](phase2-a95-turns.csv) · [Pairs](phase2-a95-pairs.csv) · [Histories](phase2-a95-histories.csv) · [Interval](phase2-a95-interval.csv) · [Comparison](phase2-a95-comparison.csv) · [Archive](phase2-a95-forks.npz)

From the repository root with PYTHONPATH set to src, run [yaw_swap.py](../experiments/06_autonomy/yaw_swap.py) in the existing body environment once for each seed 657001 through 657016. Run [leg_context.py](../experiments/06_autonomy/leg_context.py) with the --map option in the same environment. In the analysis environment run yaw_swap_report.py, leg_context.py without arguments, leg_specificity.py and yaw_swap_figure.py in that order. Use a separate working copy for regeneration. To check the published evidence without rerunning physics use the following command.

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -p no:cacheprovider experiments/06_autonomy/yaw_swap_checks.py
```
