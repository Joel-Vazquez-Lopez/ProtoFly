# 49zzgb · Does PAM output reach the MBONs carrying the learning effect?

## Plan before analysis

Use 49zzga fixed-count reductions to rank all 30 MBONs within each side. Report the top three per side with ascending root as tie breaker and number of direct PAM partners, including active partners. Include all targets in scoring. Use 49zzfn subset PAM events, full 49zzfa contacts and 49zzfc omissions. Require exact agreement with every 49zzfs output count. Sum PAM spikes arriving on each MBON before one second (18 ticks of delay) weighted by signed 49zzfy model weights. Score both the full and late (100–1000 ms arrival) windows. Report arrival coverage as the fraction of total fixed-count reduction located at MBONs with any recorded PAM arrival per panel.

For an output candidate require ≥7/8 strict LB3c increases versus LB3d with ≥3/4 per initial reward and positive mean on both subsets and full in each cohort, plus the same for full LB3c versus omission. Score decreases separately. For a terminal-only anatomical control, ignore firing and recompute coverage from the PAM roots with largest potential reach to the weighted reduction. Report the best single root and greedy cumulative coverage up to five roots (ties by ascending root), reporting left and right targets separately. Require ≥80% in each side to call a five-root set broad. This upper bound cannot show physiological coverage. No candidate can establish a native learning rule from these data alone.

## Results · broad structural access, no reliable arrivals

Left MBON05 led weighted reductions, followed by MBON01 and MBON09. On the right two MBON09 cells led, followed by MBON07. Only left MBON05 among these six received recorded PAM spikes. Coverage was 63.43% left and 10.94% right in every condition and window, including omission. No target passed either direction in either window.

The greedy anatomical screen passed 80% on each side after two roots. Right PAM12 720575940630536441 alone reached targets accounting for 72.67% left and 49.32% right. Adding left PAM11 720575940616882757 raised these to 80.92% and 85.27%. All five selected PAM cells were silent across 112 trials. This is coverage of MBONs weighted by the programmed reduction, not a measure of how much modulation a PAM neuron produces.

Run 49zzgb_targets.py. [Events](49zzgb-replay.npz) · [Targets](49zzgb-targets.csv) · [Arrival coverage](49zzgb-coverage.csv) · [Greedy order](49zzgb-order.csv)
