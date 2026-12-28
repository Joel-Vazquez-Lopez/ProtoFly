# 49zzeo · Which DPM inputs carry reproducible contrast?

## Plan before analysis

For each DPM side decompose measured late voltage into starting state, positive inputs, same-side APL and remaining negative inputs using the verified 49zzem replay. Compare LB3c minus LB3d within history for each component and the total. Require a consistent direction with absolute mean ≥0.1 mV, ≥7/8 strict wins, ≥3/4 per initial reward and absolute mean larger than mean absolute within-panel reseeding change separately for each cohort and seed. Report paired variability and reseeding magnitude. Rank components by mean absolute paired difference and by reseeding magnitude. These are descriptive contributions, not independent variance shares.

Then replace each time-varying contribution in turn with its mean across the 16 contacts in that cohort and seed, pooled over panels and histories without labels. Retain the other measured contributions. Repeat the 49zzen continuous APL reduction screen on both sides, scaling the common APL waveform when APL is replaced. Include possible crossings at zero reduction. Also isolate each component by holding the other three at their pooled trajectories. Require the same fixed reduction to pass all four sets within a side and condition. Verify the untouched condition against 49zzen. If none pass, deprioritize uniform DPM disinhibition. This retrospective attribution cannot establish a live intervention.

## Results

None of the four individual components passed even one set after applying the noise gate. Total right DPM voltage passed once. The leading source of paired variation differed by side. Left APL contributed a mean absolute 4.64 mV panel difference against 5.14 mV on reseeding. Right excitation contributed 3.64 mV against 3.63 mV. State and remaining inhibition contributed less than 1 mV mean absolute paired difference on both sides.

Replacing each component with the common trajectory, or letting only that component vary, yielded zero feasible sets for either side. The original bounds were reproduced. No single component explains a recoverable selective response under this manipulation. Uniform APL disinhibition was dropped from consideration.

Run 49zzeo_contrast.py. [Effects](49zzeo-effects.csv) · [Bounds](49zzeo-bounds.csv) · [Summary](49zzeo-summary.csv) · [Transient input screen](49zzep-arrivals.md)
