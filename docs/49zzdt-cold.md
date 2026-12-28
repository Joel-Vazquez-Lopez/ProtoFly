# 49zzdt · Persistence after full refractory restoration versus cold initialization

## Plan before recording

Repeat each of the 16 approaches under the 49zzds no-walk-restored protocol, additionally restoring BPN refractory periods at contact. Verify all cells at the network default of 2.2 ms, all five Poisson groups at zero, unchanged original approach and pre-contact events, identical poses and contacts. Continue at the contact pose for 3 seconds total without new inputs or memory updates. Report exact whole-brain spike agreement in the first second against no-walk-restored, and count changes separately. Record the last spike per group and counts in 100 ms bins.

For each matched history also start from the saved initial state at rest with the same learned trace applied and all Poisson sources zero, every cell at default refractory, v = −52 mV and g = 0. Check the same rules over 3 seconds, requiring no spikes whatsoever. A cold trial is an integrity control, not an independent training history.

Require each leading cell to maintain at least half the baseline in both 500–1000 ms and 2500–3000 ms for ≥7/8 histories and ≥3/4 per initial reward separately per cohort. Declare BPN refractory dependence only if restoration cuts counts below half of 49zzds no-walk-restored in ≥7/8 and ≥3/4 per initial reward per cohort in the first tested window. Require no late olfactory or BPN spikes to attribute maintenance to other cells. If activity persists, locate a recurrent set that remains active after all inputs stop. If it decays, quantify time to disappearance. This does not distinguish an activity attractor from an extended transient.
