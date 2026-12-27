# 49zs · Two odours in the live brain during movement

## Plan before two-source live trials

Use the continuous pilot infrastructure and 49zm geometry. Use two new pilot seeds 490901–2 and both layouts with each reward assignment, plus a no-memory control per seed and layout. Pair random draws across assignment conditions. Present two successive one-second isolated samples before movement, DM1 first on the odd seed and DM4 first on the even seed. Keep the brain running across samples. Restore only the initial KC to MBON strengths at the start of each sample and apply the same detector at 300 ms using the preceding 200 ms KC counts after the 100 ms settling period. Controls skip the memory update. Score each sample over its last 900 ms with 49zk. Choose the higher predicted match, first on ties. Keep the selected channel through the encounter.

During motion supply **both** odours to the same network at their pose-dependent rates. Sum the shared component rates from the two sources. Use the higher left or right mean receptor activity of the chosen identity channel for steering, retaining the previous direction on ties and using its initial side prediction as fallback. Give both arms 0.8 gain to test selection independently of speed of turning. Use actual DNg100 walking windows. Advance the persistent network 100 ms with the mixture before each 100 ms motion block. Never feed source coordinates or the reward label to the motor rule. End on first patch entry or after 2.4 s.

Require ≥7/8 correct rewarded contacts, ≤1 wrong, successful switching in ≥3/4 seed-layout pairs, ≥1 correct with each odour on each side, upright ≥0.8, and ≥1 sensory-state change per successful trial. Require ≥30 percentage points more correct contacts than the no-memory trajectories scored under both possible reward labels. Report timeouts, match ranking and channel tracking separately. The four unique blind trajectories provide eight paired label evaluations. This pilot tests simultaneous stimulation during navigation after separate sampling. It does not test blind source separation or learning from a new physical reward.

## Reproduction and interpretation

Run from the root with the 49z training files, local annotations, gait and the joint Brian2 and FlyGym environment. A trial starts from the same network snapshot, then follows one continuous neural clock. Each observation excludes the first 100 ms of its one-second sample. Per-sample resets affect only the KC to MBON expression weights. The second sample's resulting synaptic state persists during movement. Sampling order is confounded with seed in this small pilot. After the two samples the policy holds one selected channel. The common drive is additive. The controller reads the selected channel's actual receptor spikes and walking spikes from the same network every 100 ms. The high gain is hand-set in all arms. The approach is a test of a supervised controller with explicit channel selection.

```sh
D=experiments/05_learning
for block in 0 1; do
  PYTHONPATH=src .venv-body/bin/python "$D/49zs_mixture.py" --block "$block"
done
.venv/bin/python "$D/49zs_report.py"
.venv/bin/python "$D/49zs_plot.py"
```

In the CSVs, 0 denotes DM1 and 1 DM4 in assignment, chosen and first. Assignment −1 disables the update. First −1 means timeout. Layout is DM1's side, with 0 for left and 1 for right. Time is in milliseconds. Each 100 ms neural comparison drives two 50 ms body windows unless contact intervenes.

## Results · 27 December 2026

**Pilot passed.** The fly reached the rewarded source first in [8/8 enabled trials](49zs-results.csv). Every odour × side combination was correct twice. Switching assignment switched first contact for 4/4 seed-layout pairs. There were no timeouts. All four left contacts occurred at 1.25 s of motion and all four right contacts at 1.45 s. The two seconds of initial sampling are additional. Minimum upright score was 0.909.

All eight enabled rankings favoured the rewarded channel. All twelve trajectories reached the selected channel, including four controls. No-update controls chose DM4 three times and DM1 once. Scoring those four fixed choices under both labels gives 4/8 correct, a 50 percentage point live advantage. These are four control runs, not eight independent controls. [The traces](49zs-traces.csv) show two or three sensory changes per enabled trial and no selected-channel direction errors or ties.

![Live paths for both reward histories and disabled updates](49zs-live.png)

The control and enabled trajectories often overlap after selecting a channel. Matching the reward affects which channel is pursued. Actual turning uses an engineered comparison of left and right receptor activity. Only two new seeds were run and sample order covaried with seed. These results cannot establish natural odour learning, preference reversal within one fly or mixture recognition without pre-sampling.
