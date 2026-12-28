# 49zzcu · Direct input to active PAM populations

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Use the original 49zzbp and 49zzbs whole-neuron late spike counts and the 49zzbl signed graph. For every root of PAM05, PAM06 and PAM08 (the three active types in 49zzct), sum presynaptic count times signed edge weight excluding modified KC sources. Also report positive and negative components, and direct contributions from bilateral CB0573. Confirm recorded target counts, identities and sign decomposition. This estimates input from totals, not spike timing, membrane voltage or transmitter release.

Sum per type and hemisphere within each history. Test the LB3c minus LB3d net input across paired histories. Require strictly positive mean with ≥7/8 positive and ≥3/4 per initial reward separately in both cohorts for a reproducible candidate. Report reversal of sign by cohort. If none pass, trace direct CB0573 output targets before further interventions. If one passes, separate its upstream drivers and timing. No reweighting.

## Results

None of the six type-by-side groups passed. Every mean signed difference reversed direction. In 49zzbp the means ranged from −695 to −326 with only 1–2 positive histories. In 49zzbs they ranged from +204.375 to +399.125 with 5–6 positive histories. Direct CB0573 contributions to these targets were zero in every window.

[All target records](49zzcu-inputs.csv) · [Side-specific results](49zzcu-summary.csv) · [Direct outputs](49zzcv-targets.md). Run `.venv/bin/python experiments/05_learning/49zzcu_drive.py` with the local graph and original recordings.
