# 49zzbr · Is the early PAM difference reproducible across sensory panels?

## Plan before analysis

49zzbn showed a higher first-100-ms PAM total in 7/8 balanced sugar trials. This is post hoc. Compare reference, balanced, LB3c and LB3d recordings against the verified original empty contacts. Use the same histories, and compare the two subtype panels to one another. Evaluate whole population and both sides. Report early spike totals, positive pairs, active counts, and per-cell paired differences.

Require a mean increase of at least one early spike with ≥7/8 positive pairs and ≥3/4 per initial reward for any population or neuron. For a common candidate require the same gain direction and gate on balanced and LB3c versus empty and on LB3c versus LB3d. Report reciprocal subtype findings. If no common candidate passes, do not advance an onset rule. This uses a shared empty baseline across panel sizes, so only the matched subtype comparison controls input count. No changes to the learner.

## Results

Only the whole balanced panel passed against empty (+2.625 spikes, 7/8 increases). The reference panel gained zero on average. LB3c gained 1.25 in 5/8 positive pairs and LB3d gained 0.75 in 4/8. LB3c exceeded LB3d by 0.5 in 6/8 positive pairs. Neither hemisphere passed any comparison. No individual PAM passed any early comparison, including the reverse subtype contrast. No common candidate. Keep the early response out of the learner.

[Cells](49zzbr-cells.csv) · [Population comparisons](49zzbr-summary.csv). Reproduce with `.venv/bin/python experiments/05_learning/49zzbr_onset.py` using 49zzah, 49zzbn and 49zzbp archives.
