# A93 · Does horizontal momentum carry a turn error forward?

## Plan before simulation

Use all 168 eligible A91 comparisons across 16 recordings, including the 60 with at least 0.05 rad of signed turn difference. At each later turn onset the original and returned histories already have the same gait schedule. Recreate both trajectories. In each direction branch from an identical physical checkpoint and replace only the two horizontal free-root translation velocities to match the other trajectory's thorax velocity in its own heading frame. Rotate the donor components into the recipient heading. Apply the smallest uniform horizontal translation velocity change that achieves that match, preserving all relative joint velocities, vertical motion, angular rates, positions, contacts at intervention, neural input and gait state. No added force after that instant. This artificial intervention tests sufficiency within a fixed simulated state. It is not a proposed controller.

Read current velocity and heading on a separate refreshed copy of the physics state. Do not refresh the live contact caches prior to stepping. Verify a single free root, the requested velocity match within 1e−8 mm/s, unchanged other generalized velocities and positions, exact checkpoint restoration, unchanged walking and steering, and sham trajectories reproducing A91 poses and 1 ms upright traces within 1e−7. Stop interpretation on mismatch. Use a same-value write for the sham. Preserve every outcome including prior balance exceptions.

## Criteria

Primary comparison uses the 60 large differences defined before intervention. Count a reciprocal response only if **both** swapped turns close at least half the absolute signed-yaw gap to the donor, with up ≥0.8 from the intervention through the turn. Overshoots are scored by absolute residual. Require ≥30/60 reciprocal responses, responses in ≥8 recordings, and zero newly unstable trials across all 336 interventions. Report each direction separately, including one-way closures, sign changes, lag and cue side. Report large treatment effects (absolute change ≥0.05 rad) and unique target turns across all 168. Count prior instability separately.

Secondary sensitivity test on the full panel requires at least 20% of pairs with a stable ≥0.05 rad effect in either direction, spanning ≥8 recordings, and zero new instability. Describe the first 50 ms versus endpoint change, and whether signs move toward the donor in the four original sign disagreements. Give a 95% percentile interval for the reciprocal fraction on the large subset using 10,000 resamples of the 16 whole histories with replacement, seed 693000. These development comparisons share trajectories and do not test generalization. No default changes. Use at most two low-priority workers.

## What was held constant?

The [A91 experiment](phase2-a91.md) compared a fly following its original gait with a fly that briefly switched phase and returned to the original schedule. At the later odour turn, prior movements could leave the two bodies in different postures with different instantaneous velocities. [A92](phase2-a92.md) found an association between velocity differences and rotation in the pooled data. This test intervenes directly.

For each matched turn there are two recipients. The original recipient gets the returned trajectory's horizontal velocity. The returned recipient gets the original trajectory's velocity. Each is compared with a sham that writes back its own velocity. Within each comparison the full body state starts identical. Between recipients, body state can differ.

At a frozen checkpoint, MuJoCo refreshes a separate copy to measure the current thorax velocity and heading. The donor's forward and sideways components are rotated into the recipient's heading frame. A single change in horizontal root translation shifts all body segments uniformly. The code does not change joint motion relative to the body, vertical velocity or rotation at that instant. Ground forces, muscle commands from existing feedback and movement can then evolve. Foot positions are fixed at the intervention. Contact forces during the next step can change. This tests the initial horizontal velocity alone. It does not impose a new velocity throughout a turn.

For each direction the residual is the absolute distance in radians between the swapped outcome and the other history's sham outcome. The baseline gap is the distance between the two sham outcomes. A ratio of 1 means no reduction and 0 means matching the other outcome. Both ratios must reach 0.5 or below with balance preserved to count as reciprocal. A change in the sign of a very small angle need not imply a large effect.

Only later turns that began after the gait schedule had returned in A91 were eligible. Repeated requests can lead to the same target turn. The recording is the resampling unit. This is a paired development experiment with prescribed sensory input. It cannot establish generalization, reward learning or navigation.

## Results

**Neither test passed.** Replacing horizontal velocity alone did little to reproduce the other trajectory's steering. All 336 interventions and their shams stayed upright through the measured turn. The lowest intervention up was 0.855. One returned trajectory (657003, request 90) had crossed the threshold earlier in A91 and recovered before this intervention. It remains in the analysis.

The 168 pairs cover 110 distinct target turns across all 16 recordings. Among the 60 preselected large gaps, **0/60** closed by half in both directions against 30 required. Only two closed in one direction, both right cues in recording 657006. The 95% resampled interval for reciprocal closures was [0%, 0%]. Every resample necessarily contains zero successes. This does not imply zero probability on new histories.

| Large original gaps | Pairs | Closed on original | Closed on returned | Both |
|---|---:|---:|---:|---:|
| Next left | 13 | 0 | 0 | 0 |
| Next right | 18 | 0 | 1 | 0 |
| Second left | 15 | 0 | 0 | 0 |
| Second right | 14 | 1 | 0 | 0 |

Only 1/168 pairs (0.60%) reached the secondary 0.05 rad threshold in either direction, against 20% required. The one large effect was on the original trajectory of 657007, request 63, next right turn. The intervention reduced signed rotation by 0.077 rad and increased the gap. It remained a correct right turn.

![Reciprocal gap closure and absolute turn effects](phase2-a93-comparison.png)

### Timing and direction

Median absolute change was 0.000215 rad after 50 ms and 0.001878 rad at the end. The largest initial change was 0.01798 rad. The only large endpoint effect emerged later. [A94](phase2-a94.md) compares walking and stopped starts.

None of the four original sign disagreements changed direction under either swap. The two sign flips elsewhere were both correct-to-wrong on the same original right turn, 657013 epoch 7, reached from requests 82 and 96. One was a second turn and one a next turn. Both changed a weak +0.01248 rad into a value between −0.00049 and −0.00044 rad. No returned-history or left sign flipped. There was no steering benefit.

### Decision

Keep the controller unchanged. In these replays instantaneous horizontal velocity was insufficient to explain the earlier differences. The experiment leaves angular motion, posture, joint velocities and the preceding contact trajectory unresolved. A useful next test would exchange the initial yaw rate separately with the same sham and stability controls, verifying the induced segment velocities. An angular intervention can affect foot slip and must be interpreted separately from translation.

### Verification and evidence

All eligible pairs were retained. Refreshed copies confirmed the target velocity in the recipient frame. Only two root translation components changed. Native and returned sham poses, controls and 1 ms up matched their A91 archives within 10⁻⁷. The tests independently reconstruct the velocity transfer using complex rotations and check signed rotation from the saved poses.

[Criteria](phase2-a93-gates.csv) · [All swaps](phase2-a93-turns.csv) · [Pairs](phase2-a93-pairs.csv) · [Histories](phase2-a93-histories.csv) · [Interval](phase2-a93-interval.csv) · [Physical archive](phase2-a93-forks.npz)

From the repository root with PYTHONPATH set to src, run [momentum.py](../experiments/06_autonomy/momentum.py) in the existing body environment once per seed from 657001 through 657016. Then run [momentum_report.py](../experiments/06_autonomy/momentum_report.py), [velocity_context.py](../experiments/06_autonomy/velocity_context.py) and [momentum_figure.py](../experiments/06_autonomy/momentum_figure.py) in the analysis environment. Use a separate working copy for regeneration. Verify the published archives without rerunning physics with the following command.

```bash
PYTHONPATH=src .venv/bin/python -m pytest -q -p no:cacheprovider experiments/06_autonomy/momentum_checks.py
```
