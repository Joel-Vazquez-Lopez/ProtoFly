# A92 · Is the velocity difference a heading effect?

## Plan before analysis

A91 measured world-frame velocity differences. Two otherwise similar flies facing different directions can show a large difference on that measure. Project each onset velocity onto its own horizontal forward and lateral axes. Measure the norm of the difference in those two components, absolute world-vertical angular velocity difference and whether any tarsal contact changed. Use every eligible A91 returned-phase turn and keep unstable rows. Compare ≥0.05 rad yaw changes against smaller changes at each lag. No model fitting.

For each recording with both outcomes at a lag, subtract the median for smaller changes from the median for larger changes. Require a positive velocity gap for ≥75% of informative recordings at each lag with ≥8 informative recordings per lag and a positive pooled median gap at each lag. Use the same descriptive screen for angular velocity and changed-contact frequency, counting ties as nonpositive. Repeat after retaining only the earliest request per recording and target turn within each lag. Require both analyses to pass before prioritizing a measure. This exploratory screen cannot prove causal attribution or provide an online signal since paired state differences require a counterfactual.

For the known 657003 request at window 90, trace up and the six contacts, time of the first threshold crossing, minimum up, milliseconds under 0.8, and recovery through the available follow-up. Call the excursion brief if each branch spends ≤10 ms below threshold and remains ≥0.8 throughout the final 100 ms. Keep the A91 failure regardless. No controller changes or additional physics.

## Results

**The balance dip met the brief-excursion criterion. None of the motion or contact measures met the consistency criterion.**

Both interventions in 657003 at window 90 first crossed below 0.8 at +54 ms and reached their minimum at +55 ms. Keeping the switch reached 0.7922 and spent 3 ms below threshold. Returning reached 0.7964 and spent 2 ms below threshold. Both stayed above 0.928 over the final 100 ms of the 1,150 ms follow-up. Neither overturned. The original minimum was 0.8628. At +50 ms both interventions still had tarsal contact on left front, left hind, right front and right middle. The original had left middle, right front, right middle and right hind. Contact is sampled at 50 ms, so the exact contact state at +55 ms is unresolved. The original A91 balance failure stands.

### Does velocity explain later rotation?

Differences persisted after accounting for heading. The table compares returned and native trajectories at the start of the later turn. Small and large refer to absolute changes in turn angle below or at least 0.05 rad. The final column counts recordings in which the large-change group had a higher value. Recordings must contain both groups to contribute.

| Turn | Onset difference | Small | Large | Positive gaps |
|---|---|---:|---:|---:|
| Next | Median body-frame velocity, mm/s | 0.444 | 0.862 | 10/14 |
| Second | Median body-frame velocity, mm/s | 0.249 | 0.684 | 7/13 |
| Next | Median vertical angular velocity, rad/s | 0.228 | 0.506 | 9/14 |
| Second | Median vertical angular velocity, rad/s | 0.108 | 0.278 | 7/13 |
| Next | Any changed foot contact | 12.1% | 25.8% | 7/14 |
| Second | Any changed foot contact | 20.0% | 31.0% | 6/13 |

Each pooled comparison was positive, but no measure reached 75% of informative recordings at both lags. The earliest-request sensitivity check retained the same rows. Repeated targets occurred across lags, never twice within a lag. No single measurement warrants a controller rule. A next test could alter only the thorax's horizontal velocity at matched checkpoints while holding pose, leg configuration and phase fixed. This would test the causal role of momentum and should include a sham restoration control.

[Body-frame measurements](phase2-a92-motion.csv) · [Pooled comparisons](phase2-a92-summary.csv) · [Recording-level differences](phase2-a92-gaps.csv) · [Balance](phase2-a92-excursion.csv) · [Contacts](phase2-a92-contacts.csv) · [Analysis](../experiments/06_autonomy/relative_motion.py)
