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
