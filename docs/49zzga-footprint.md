# 49zzga · What would remain inside the active PAM footprint?

## Plan before analysis

Use the 156 archived 49zzcs two-odour observations, pre-trial traces, KC order, MBON outputs and fixed 49zzcg coefficients. Require score reconstruction within 1e-7 and exact choices. Use the 49zzfy nonzero edges for four masks: unrestricted, either endpoint contacted by any active PAM, both contacted by the same active PAM, and both contacted by the same modeled PAM regardless of firing.

For each mask compute the reduction in weighted KC emission counts caused by the programmed multiplier, at fixed recorded spike counts. Sum over sniff pairs, report each target side separately and the portion on MBONs with nonzero reader coefficient. Predefine retention as ≥80% of unrestricted reduction per side and ≥80% of reduction on reader targets. Separately test an output-only diagnostic retaining KC terms and only those MBON terms where at least one masked edge exists. Require ≥95% original choices overall and no losses on correct late branch choices (offsets +2 and +3). Report KC terms alone too. These are different diagnostics. Changing weights cannot change the actual proxy score with all recorded output counts fixed. Neither test predicts the behavior of a rerun.

If the shared active mask has zero effective change, verify the disconnect by intersecting the KCs on those pairs with sensory activity, eligibility and nonzero multipliers. Before any live restriction require a nonempty effective signal.
