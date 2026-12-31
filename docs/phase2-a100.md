# A100 · How do the six legs generate and cancel yaw torque?

## Plan before simulation and analysis

Replay all 16 A81 memory histories on A57 inputs, seeds 657001–657016. Retain all 135 strong reversals, including turns with no walking. No perturbation or change to motor commands. At every 0.1 ms physics tick during strong reversals sum each leg's world-vertical ground moment about the whole-fly centre of mass. Include both horizontal force terms (x times Fy minus y times Fx) and the contact couple. Record other ground contacts separately. Accumulate signed, positive and negative moment impulses per leg and horizontal force impulses in 1 ms bins. Keep a contact-level sample at every 50 ms boundary. Keep root actuator, passive and applied contributions separate. A vertical adhesion force alone has no vertical-axis moment. No inference about unmeasured neural causes.

## Validation before interpretation

Require sham poses, controls and 1 ms up within 1e−7 of A81. Check force signs against FlyGym at 50 ms boundaries to 1e−7 absolute or 1e−8 relative. Check contact moments against the free-root constraint wrench about the same centre. Require aggregate absolute discrepancy ≤1% of gross absolute leg impulse. Independently compare net angular impulse including other external terms to changes of whole-fly vertical angular momentum at 1 ms and 50 ms. Require sum of absolute 1 ms errors ≤10% of summed absolute 1 ms momentum changes, and sum of absolute 50 ms errors ≤15% of summed absolute 50 ms changes. Report both, including per-history results and non-leg contributions. If any aggregate check fails, diagnose before drawing leg-level conclusions. Preserve failed checks. Whole-body momentum and thorax heading are distinct.

## Scoring and pass criteria

Align signs to the requested turn for scoring only. Within each tick separate the sum of positive leg moments from the magnitude of negative ones. Define simultaneous cancellation as twice the smaller divided by the sum, aggregating numerator and denominator over time before dividing. This excludes braking at a different time. Compare correct and missed reversals, including the first 100 ms and later remainder separately. For a recurring excess-cancellation signal require a median miss-minus-correct difference ≥0.10 overall, positive on both cue sides and positive in ≥75% of ≥8 histories containing both outcomes. For a competing early-drive deficit require median signed net leg impulse divided by gross leg impulse during the first 100 ms lower on misses by ≥0.10, with the same side and recording criteria. Zero gross impulse gives an undefined fraction, counted and reported. Report the first 100 ms change in heading, the number of early wrong turns that recover and early correct turns that are lost.

For each leg report helpful, opposing and signed impulse by direction and outcome. Count the largest opposing contributor per miss (no credit on ties or zero). Call a leg recurrent only for ≥half of misses and ≥one-third of misses on each side. Report walking and stopped portions separately. No controller tuning or independent validation claims. At most two low-priority workers.

## Results

All 16 physical replays matched A81. The fly turned correctly on 115/135 reversals (55/67 left, 60/68 right). **No leg or torque measure cleared the registered criteria.** These are replays of previously recorded sensory histories. The controller received no cue schedule.

![Simultaneous cancellation and early net impulse by direction and outcome](phase2-a100-comparison.png)

| Median across turns | Correct | Missed |
|---|---:|---:|
| Simultaneous cancellation | 88.72% | 94.60% |
| First 100 ms | 85.96% | 86.12% |
| Remaining time | 87.87% | 96.06% |
| Signed early impulse / gross | 0.000007% | −0.00172% |
| Signed early heading change, radians | 0.00000022 | −0.1034 |

The cancellation gap was positive in 12/12 informative histories and on both sides (+5.04 points left, +8.01 right). The pooled 5.88 points fell short of 10. The early impulse deficit had the expected sign in only 7/12 histories. All full, early and later fractions were defined. Two walking and 35 stopped portions had zero gross impulse. At 100 ms, 50/65 initially wrong turns recovered (36 left and 14 right), and 5/70 initially correct turns were lost (4 left and 1 right). Tiny angles count by sign, so these changes need not be large.

The right middle leg led opposition in 9/20 misses (5 left, 4 right). The right hind led in six left misses, the left front in four right misses and the left middle in one left miss. The right hind also opposed successful left turns. The [six-leg totals](phase2-a100-summary.csv) give helpful, opposing and signed impulse in simulation units by side (+1 left), outcome and portion, including walking and stopped. [Individual contributions](phase2-a100-legs.csv) separate both force terms and the contact couple. Totals depend on time and group size. Opposing torque can support balance or braking.

## Validation and reproduction

Maximum sampled force discrepancy was 8.89e−16 or less. The integrated constraint discrepancy was 4.27e−16 of gross impulse. Momentum errors were 0.306% at 1 ms and 0.207% at 50 ms. Non-leg, passive and applied contributions were zero. Absolute root actuator contributions were below 6e−15 per history. Net impulse describes a change in angular momentum. It cannot alone determine thorax heading.

[Checks](phase2-a100-checks.csv) · [Per history](phase2-a100-validation.csv) · [Gates](phase2-a100-gates.csv) · [Differences](phase2-a100-differences.csv) · [Dominance](phase2-a100-dominance.csv) · [Turns](phase2-a100-turns.csv) · [Physical archive](phase2-a100-body.npz)

From the repository root with PYTHONPATH=src, run [yaw_torque.py](../experiments/06_autonomy/yaw_torque.py) with each seed from 657001 through 657016 in the body environment. In the analysis environment run [yaw_torque_report.py](../experiments/06_autonomy/yaw_torque_report.py), then [yaw_torque_figure.py](../experiments/06_autonomy/yaw_torque_figure.py). The archived body file also supports direct verification with pytest on [yaw_torque_checks.py](../experiments/06_autonomy/yaw_torque_checks.py). [A101](phase2-a101.md) examines the walking-time difference.
