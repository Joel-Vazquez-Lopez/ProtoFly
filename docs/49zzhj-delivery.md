# 49zzhj · Which candidates can deliver excitation to PAM?

## Plan before analysis

Use 49zzhi excitation-only candidate replay from rest as a deliberate intervention. Apply 49zzhf reset and refractory rules and verify first crossings. For each of the 72 links compute the peak from its candidate alone. At each of the 17 partners reconstruct the signed baseline from all recorded inputs, verify counts against 49zzha and positive peaks against 49zzfs, then add all simulated candidate arrivals through every positive connection from the 49 cells including weaker links. Test with and without the baseline. Compare leave-one-out crossings to identify necessary contributors. No change to live weights. These artificial trains need not maximize output after resets.

For each mode require >7 mV on ≥7/8 rewards and ≥3/4 per initial reward for A, B and full in each cohort. Require no control crossings for selectivity. Report unreliable and nonselective delivery separately, including the contribution of each side. If excitation transfers without specificity, test whether any fixed retained fraction of recorded inhibition at a contributing source can separate contacts before proposing a live intervention.

## Results · one marginal crossing with background

None of the 72 original links or 35 weaker positive links crossed alone. The strongest single contribution came from left DPM to left PAM11 at 4.497 mV. Summing artificial trains without background gave two reward and two control crossings at 720575940616882757, and ten reward and 23 control crossings at 720575940619101062. Restoring recorded signed background left one reward crossing and no control crossings across all 17 targets. No target passed reliability.

On that one trial, removing either DPM or right KCab 720575940613478422 separately erased the left PAM11 crossing. The peak exceeded threshold by only 0.000654 mV. This involved removal of all inhibition at the candidates, fixed background and no recurrent response. [49zzhk](49zzhk-inhibition.md) independently checks this event.

Run experiments/05_learning/49zzhj_delivery.py. [107 links](49zzhj-links.csv) · [Targets](49zzhj-summary.csv) · [PAM inputs](49zzhj-replay.npz) · [Metrics](49zzhj-metrics.npz). Peak axes are contact, mode and ascending PAM root. Modes are baseline, added trains and combined. Alone and without use CSV link order. Counts refer to candidate emissions reaching PAM inside the window.
