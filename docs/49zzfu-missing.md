# 49zzfu · Which missing inputs persist across protocols?

## Plan before analysis

Use 49zzfs positive events and the corrected fixed edges. Verify all recorded total drives by matrix multiplication. For the 109 silent endpoints with positive edges but no subset arrivals, count intersections with the earlier 49zzek set, full-panel absence and omission absence. Separately report sources active on subsets, full LB3c, full LB3d and omission among all positive edges. Report counts for both target sides.

Freeze the persistent set as subset-missing endpoints with no effective positive input in any of the 112 trials. Call absence stable if ≥90% of the 109 persist and ≥90% were missing in 49zzek. Count unique direct positive sources to the persistent set, flag any spikes too late to contribute, and count distinct endpoints reached by DPM and by all other sources. Exclude PAM, stimulated cells, learned-weight recipients and the two previously tested DPM cells from the next replay. If any remaining sources exist, test whether recorded excitation could recruit them, without altering weights. If absence is unstable, inspect the changing cells before generalizing.

## Results · absence persisted

104/109 cells received no effective positive input across 112 recordings. 107/109 were also missing from the earlier late-window screen. Both stability criteria passed. Of 1,499 positive sources, 142 contributed on at least one subset trial, 130 on full LB3c, 136 on full LB3d and 132 on omission. Matrix multiplication reproduced every recorded positive drive.

The persistent set comprises 50 left and 54 right cells. All 387 direct positive sources to those cells were silent, including the final ticks. DPM covered 56 targets and other sources covered 101, with overlap. Excluding six PAM cells, two learned-weight recipients and two DPM cells left 377 sources covering 101 targets. No stimulated receptor was a direct source to this set.

Run 49zzfu_missing.py. [Counts](49zzfu-replay.npz) · [Endpoints](49zzfu-cells.csv) · [Sources](49zzfu-sources.csv) · [Activity](49zzfu-activity.csv)
