# A63 · Anticipating posture at touchdown

## Plan before analysis or simulation

Use 16 frozen A57 histories 657001–657016 with A56 walking, A54 steering and A59 Blend. Run 12 s each in untreated Blend, forecast and present-lean arms. Require Blend pose and millisecond up agreement with A59 within 1e−7. Use at most two low-priority workers. No retuning, default changes or cue timing inputs.

At 1 ms record all leg-ground contacts, including through stops. Record every off-to-on transition and distinguish tarsal contact. For each leg report touchdown phase relative to scheduled swing onset (40 ms swing, 60 ms stance), stop events and first returns after becoming airborne in a complete 100 walking-ms cycle. Distinguish absent liftoff, missing returns and incomplete cycles. Contact means any leg segment for consistency with A62. Multiple contacts may reflect chatter. Report first-contact latency after the decision separately.

## Online rule

Decide 10 ms into swing for each airborne leg. Track its first subsequent contact for up to 90 elapsed ms including pauses. At that contact, learn the change in yaw-aligned horizontal thorax up (lean) from decision to landing. Use a separate online ridge regression per leg, reset per history, initially predicting zero change. Features are 1, current lean xy and five times its change over the preceding 5 ms, with identity regularisation. Fit only completed observations before the current decision. Cap predicted change at 0.30 in magnitude. Evaluate both predictions on identical untreated events before first up below 0.8, including cold starts. No future measurements enter a decision.

For upright-facing flies (up positive), direct the A62 0.10 mm Jacobian request toward forecast lean if magnitude ≥0.15. Compare the same rule with present lean. Keep 0.2 damping, cap added offsets at 0.08 rad, smooth in over 5 ms and out in the last 5 ms of swing. Cancel on sensed contact. Leave stance, adhesion, stops, gait phase and steering unchanged. No external forces or posture clamps. These are engineering hypotheses on a development panel.

## Pass criteria

Require pooled mean Euclidean touchdown lean error at least 10% lower than present lean, improvement in ≥12/16 histories and ≥4/6 legs with ≥50 observations each. Report each leg even if sparse. For placement compare measured contact centroids relative to the thorax in yaw-aligned coordinates against Blend at the same seed, leg and swing. Require both airborne at decision with both landings before first loss. Project onto forecast request direction. Require ≥50 paired forecast requests across ≥8 histories, median shift ≥0.01 mm and >50% positive.

Apply A61's ten physical gates. Require 16/16 upright at 1 ms, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% each direction, ≥36/48 late turns and ≥90% A56 median speed. Report A57 separately. Require 657001 and 657014 upright for paired rescue. Claim anticipatory advantage only if forecast passes prediction, placement and all physical gates with more upright histories and no fewer reversals than present lean. Verify causal updates, timing, offsets, contacts, phase, steering and stops. Retain all outcomes and stop after A63.

## Results

**The predictor passed. Foot placement, rescue and the combined control test failed.** Using only completed contacts, the estimator reduced mean error in the horizontal thorax up vector from 0.16874 to 0.08494 across 6,818 untreated landings, a 49.7% reduction. Every history improved (35.3–52.9%) and every leg improved. The estimator predicts lean conditional on a landing. It gives no probability that the foot will reach the ground in time.

![First contact timing and held-forward versus predicted posture error](phase2-a63-timing.png)

### When did each leg touch down?

In untreated Blend, the dashed line marks scheduled stance at 40 walking ms. The first return follows the first sampled airborne point in each complete cycle. A leg already airborne at swing onset can return immediately. The decision at 10 ms considers only airborne legs, so its subsequent contact can be a later return. Decision latency uses elapsed time including pauses.

| Leg | First return median (middle 50%), walking ms | Median latency after decision, ms | Scored landings / eligible before loss | Error reduction |
|---|---:|---:|---:|---:|
| Left front | 5 (3–9) | 15 | 869/903 | 16.0% |
| Left middle | 53 (14–59) | 44 | 1,166/1,224 | 54.8% |
| Left hind | 58 (14–59) | 48 | 1,197/1,245 | 54.4% |
| Right front | 49 (45–54) | 39 | 1,305/1,357 | 67.0% |
| Right middle | 5 (3–6) | 7 | 1,179/1,179 | 21.7% |
| Right hind | 12 (5–13) | 3 | 1,102/1,103 | 35.9% |

All 8,037 complete pre-loss leg cycles included an airborne sample and a return. We separated 96 incomplete cycles and 429 complete cycles crossing or following the loss. All 21,453 pre-loss contact onsets included a tarsal contact, 67 during stops. Repeated touches can be brief. Contact alone does not establish weight support. Left hind first returns often occurred after A62's 50 ms observation endpoint.

### What changed when the fly acted on its forecast?

| Metric | Blend | Forecast | Present lean |
|---|---:|---:|---:|
| Upright | 15/16 | 15/16 | 15/16 |
| Upright pauses | 12/16 | 12/16 | 12/16 |
| Correct reversals | 108/135 | 104/135 | 112/135 |
| Left | 53/67 | 53/67 | 57/67 |
| Right | 55/68 | 51/68 | 55/68 |
| Late | 37/48 | 35/48 | 38/48 |
| Median speed, mm/s | 10.25 | 10.19 | 10.20 |
| Full physical passes | 3/16 | 2/16 | 4/16 |

Forecast passed 4/10 mechanical criteria. Initial turn, advance and recovery each reached 15/16 and speed reached 99.45% of A56. Present lean passed 8/10, missing balance and upright pauses. Both failed the historical A57 panel with 10/16 timely command sequences and fewer than 12 full passes. Both kept 657001 upright and lost 657014.

Of 2,641 forecast requests, 76 had no observed landing within the available window. Across 2,379 valid pairs in 16 histories, 1,375 (57.8%) shifted toward the request. The median shift of 0.00136 mm missed the 0.010 mm requirement. Present lean had 1,906 requests, 48 unobserved, 1,746 pairs, 1,209 positive shifts (69.2%) and median 0.02184 mm. Pairing requires an observed, pre-loss landing in both the intervention and Blend. The interventions select different opportunities. Shifts may include earlier changes in trajectory.

An exploratory timing split helps explain the small pooled shift. Of paired forecast requests, 673 landed before scheduled stance with median shift +0.05713 mm. The other 1,706 (71.7%) landed at or after stance, by which point the correction had faded. Their median was −0.00033 mm. Present lean showed a similar split (+0.06476 mm for 913 early and +0.00017 mm for 833 later landings). Leg identity, posture and timing vary together, so this comparison cannot isolate a cause.

### Why the original fall remains unresolved

At 1570 ms in 657014, both controllers requested adjustments to the left middle and right front legs. Neither leg made contact in the next 90 ms in any arm. Forecast crossed the upright threshold at 1613 ms and the other arms at 1614 ms. This failure therefore contributes to the balance score but supplies no touchdown posture target for those requests. An important next question is whether an airborne foot can reach load-bearing contact before the body tips, especially when nominal stance has already begun.

These are reused, frozen neural command histories. The regression and motor rule are engineered additions. This experiment provides no evidence of a learned neural balance circuit or successful closed-loop navigation. No default changed and no follow-up ran.

### Verification and reproduction

Protocol e924094 preceded simulation. All 48 replays finished. All 16 Blend replays matched A59 within 1e−7. Eleven tests across A59–A63 passed. The analysis independently refits each forecast from earlier observed landings, checks every contact transition, action gate and offset bound, and reconstructs physical scores. Runtime assertions check sensed contact and swing phase. The 0.08 rad limit applies to the added offset. Contact cancellation can still produce abrupt command changes.

From the repo root set PYTHONPATH=src. With the existing weights and body environment run experiments/06_autonomy/touchdown.py using .venv-body/bin/python once per seed 657001–657016. Completed files are skipped. Use .venv/bin/python for touchdown_report.py and touchdown_figure.py in the same folder. Audit the published data directly with

```sh
PYTHONPATH=src .venv/bin/python -m pytest -q experiments/06_autonomy/{touchdown,swing,leg,reflex,stance}_checks.py
```

[Leg summary](phase2-a63-legs.csv) · [Contacts](phase2-a63-contacts.csv) · [Cycles](phase2-a63-cycles.csv) · [Decisions](phase2-a63-decisions.csv) · [Prediction errors](phase2-a63-errors.csv) · [Placement](phase2-a63-placement.csv) · [Timing split](phase2-a63-windows.csv) · [Histories](phase2-a63-histories.csv) · [Turns](phase2-a63-epochs.csv) · [Criteria](phase2-a63-gates.csv)

[Blend](phase2-a63-blend.npz) · [Forecast](phase2-a63-forecast.npz) · [Present lean](phase2-a63-present.npz). Archives retain A59 poses, up and controls. Lean and contact counts (all, tarsal) include time zero. Touches store ms, leg and relative centroid xy. Events store ms, walking ms, leg, prior landing count, predicted lean xy, action and seven joint offsets. Leg indices start at zero in LF, LM, LH, RF, RM, RH order.
