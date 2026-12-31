# A64 · Hold a foot correction until the leg supports weight

## Plan before analysis or simulation

Replay all 16 A57 histories (657001–657016, 12 s each) with unchanged walking, steering and Blend gait. Use A63 present lean, the better steering arm. At 10 ms into swing request the same bounded Jacobian adjustment for airborne legs with vertical up positive and horizontal lean ≥0.15. Compare three arms from identical resets.

* Original reproduces A63 present, cancelling on touch or fading by nominal stance. Require poses and 1 ms up within 1e−7.
* Timed holds until 50 walking ms after request, then fades over 5 walking ms.
* Load holds until confirmed support or a 75 walking-ms timeout, then fades over 5 walking ms.

All ramp in over 5 ms. If support occurs during ramp, fade from the attained value. Keep the offset through nominal stance when necessary. Freeze the entire pose and offset during stops, still sensing support and latching release for restart. No new decision on a loaded foot, changes to adhesion, gait frequency, neural commands or external forces. At most two low-priority workers. No retuning or defaults changed.

Record per-leg vertical ground reaction every ms and cross-check against FlyGym. To avoid mistaking adhesion for weight support, conservatively subtract the full commanded adhesive force (40 simulator units per active leg) from that leg's vertical reaction. Require tarsal contact and residual upward force ≥10% of model weight for three consecutive samples. This proxy can undercount support if adhesion is only partly engaged. Distinguish first touch, confirmed support and timeout.

## Pass criteria

Use requests before first vertical up below 0.8 with a full 75 elapsed-ms observation window. Count loss before confirmation as failure. For all three arms report support rate, time to support and whether the correction was still nonzero at confirmation, measured immediately before release. Require ≥80% of load requests supported within the window and ≥95% of those still corrected at confirmation. Require ≥50 matched pre-loss support pairs across ≥8 histories against original at identical seed, leg and request time. Project change in tarsal contact centroid relative to thorax in yaw-aligned coordinates at first confirmation onto load request direction. Require median ≥0.01 mm and >50% positive. Report late support (confirmation ≥30 elapsed ms after request) separately. Compare against timed release to isolate whether sensing load helps.

Apply the ten A61 physical gates. Require 16/16 upright at 1 ms, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% each direction, ≥36/48 late turns and ≥90% A56 median speed. Report A57 separately. Require 657001 and 657014 upright for paired rescue. Claim a load-specific advantage only if load passes support, placement and all ten gates with more upright histories and no fewer reversals than both controls. Audit sensor timing, offset limits, phase, steering, stops and release. This is a reused development panel with hand-designed feedback. Report failures and stop after A64.
