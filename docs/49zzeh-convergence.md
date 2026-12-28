# 49zzeh · Can native convergent excitation recruit the six targets?

## Plan before analysis

Use the original 64 intact 49zzdh and 49zzdj recordings. Gather every nonzero fixed input into the same six PAM cells with 49zzeb, verifying all late input counts. Reconstruct their late subthreshold 49zzea voltage from 99.9 ms with exact delayed events, estimating the initial synaptic state from the first voltage transition. Require error ≤1e-6 mV through 999.9 ms and no target spikes. Retain the native starting state and all arrivals from 99.9 ms. Decompose positive, negative and starting contributions to the late means. Report the three largest positive and negative sources by mean LB3c effect for each target, chosen on original bp then held fixed.

For an optimistic fixed-input test delete all negative arrivals from 99.9 ms, leaving the measured initial state. Separately start at rest with no synaptic state to bound the selected positive trains alone. Compare each to unmodified measurements. For each endpoint require ≥7/8 LB3c crossings and ≤1/8 LB3d crossings in every set, with ≥3/4 correct per initial reward and panel. Report nonselective recruitment. If positive arrivals alone are insufficient, identify missing excitation. If both panels cross, prioritize the source of common inhibition and test whether the selective relay signal could interact with it without generic disinhibition. No live edits or adoption.

## Results

The native reconstruction matched within 1.08 × 10⁻¹² mV. None of the 384 target-contact combinations crossed in any condition. Four cells received no positive arrivals in any scored window. At PAM01 720575940631688808, right LAL198 provided a small positive contribution in original bp only. At PAM15 720575940642631387, left PPL107 was the leading positive source. Even this target remained at least 5.361 mV short in positive-only replay.

Left APL led the inhibitory rankings at three targets, left LHCENT3 at two and right MBON09 at one. Removing all late inhibitory arrivals could not compensate for the missing excitation. Zero-effect ranks in the source table indicate structural inputs without measured contribution. The initial synaptic state was inferred from one transition, so the remaining samples provide the reconstruction check.

Run 49zzeh_convergence.py. [Replay](49zzeh-replay.npz) · [Sources](49zzeh-sources.csv) · [Voltage components](49zzeh-trials.csv) · [Gates](49zzeh-summary.csv) · [Population comparison](49zzei-population.md)
