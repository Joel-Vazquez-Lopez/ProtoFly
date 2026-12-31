# A94 · When can an initial velocity difference affect a turn?

## Plan before viewing A93 outcomes

Use only the completed A93 archives. A given translational impulse might matter more if the body is walking at the instant of the velocity swap. Classify each pair by the existing unmodified walking command during the first 50 ms, checking agreement in all four trajectories. Use every eligible pair, including repeated target epochs. Count distinct recordings and targets. No new controller or physics.

For each pair take the mean of the two absolute signed-yaw effects, at 50 ms and at the end of the turn. Compare walking versus stopped at each time. Report the median magnitude of the imposed horizontal velocity change in both groups. As a secondary check, divide each pair's endpoint measure by imposed velocity magnitude if at least 0.1 mm/s, and report exclusions. No causal claim about walking, which was not randomized.

Only prioritize walking state as a moderator if each group has ≥20 pairs, the larger median endpoint response is at least twice the smaller and exceeds it by ≥0.01 rad, and the same direction occurs in ≥75% of ≥8 recordings represented in both groups. Require agreement in direction for the normalized medians. Equal group medians do not pass. Separately report the number of large endpoint effects already ≥0.05 rad at 50 ms versus those emerging later. Do not interpret repeated observations as independent. Do not change A93 scoring.

## Results

**The walking-state screen failed.** The median endpoint effect was larger for walking starts in 14 of 15 informative histories. The pooled difference of 0.00679 rad missed the required 0.01 rad. The median velocity perturbation was also much larger when walking. After dividing by its magnitude the ordering reversed, with only seven qualifying stopped pairs. The data do not establish walking state as a reliable modifier.

| Measure | Walking | Stopped |
|---|---:|---:|
| Pairs | 122 | 46 |
| Distinct targets | 80 | 30 |
| Recordings | 16 | 15 |
| Median imposed velocity difference (mm/s) | 0.8420 | 0.00171 |
| Median absolute effect at 50 ms (rad) | 0.000764 | 2.15 × 10⁻⁷ |
| Median absolute effect at turn end (rad) | 0.00679 | 5.62 × 10⁻¹⁰ |
| Excluded below 0.1 mm/s for normalization | 16 | 39 |
| Median normalized endpoint effect (rad per mm/s) | 0.00711 | 0.01501 |

Of 336 swaps, 335 stayed below the 0.05 rad effect threshold at both measured times. One exceeded it only by the endpoint. The classification refers to the first walking command, not the fly's measured speed. See [A93](phase2-a93.md) for the reciprocal test and reproduction steps.

[Pair data](phase2-a94-pairs.csv) · [Group summary](phase2-a94-summary.csv) · [Within recordings](phase2-a94-within.csv) · [Timing](phase2-a94-timing.csv) · [Criteria](phase2-a94-gates.csv)
