# 49zzef · Live CB0542 amplification at left CB0546

## Plan before recording

Repeat the 64 matched 49zzea simulations with only the two verified CB0542 → CB0546 weights multiplied by eight from 99.9 ms to the end of contact. Restore exactly. Keep the 100 Hz taste stimulus and original and reseeded contact schedules. Require exact whole-brain spike agreement with the intact trial through the sample before the first predicted relay spike, or the full contact for predicted silence. Require the exact predicted first spike time, including the 1.8 ms delay. Verify native voltage at the relay through first crossing within 1e-6 mV before interpreting downstream changes. Log feeding counts even if altered.

Require at least one late spike at CB0546 on ≥7/8 LB3c and ≤1/8 LB3d trials in each cohort and seed condition, with ≥3/4 correct per initial reward and panel. Apply the same rule separately to each of the six left PAM targets and their pooled response. For each endpoint also require mean late LB3c minus LB3d voltage ≥0.1 mV with ≥7/8 positive and ≥3/4 per initial reward for a voltage pass. Report the full 307-cell late totals by hemisphere, relay counts and first spike times. If only the relay passes, measure the direct contribution to each silent endpoint and its remaining gap. A passing endpoint requires independent histories before use. This is a hand-set diagnostic. Preserve the default learner.

## Results

**The live relay passed. All six PAM targets failed recruitment.** All 64 contacts matched intact whole-brain spikes until the predicted divergence, including full agreement on silent controls. The 32 LB3c first spikes occurred exactly on the predicted ticks, 109.4–219.9 ms after contact. Maximum relay voltage reconstruction error through first crossing was 8.18 × 10⁻¹³ mV or less. Both weights were restored exactly.

| Cohort and contact seed | Relay spikes LB3c / LB3d | All left PAM | All right PAM | Feeding counts |
|---|---:|---:|---:|---:|
| bp original | 107 / 0 | 184 / 200 | 425 / 425 | 100 / 106 |
| bp reseeded | 94 / 0 | 171 / 191 | 409 / 429 | 55 / 114 |
| bs original | 101 / 0 | 136 / 156 | 337 / 358 | 64 / 113 |
| bs reseeded | 93 / 0 | 182 / 186 | 425 / 409 | 49 / 119 |

The relay fired in 32/32 LB3c contacts and 0/32 LB3d. The six connected left targets had zero spikes even when pooled. Three passed the voltage gate in all four sets, PAM01 720575940625683716 and 720575940631688808 and PAM06 720575940631117586. This demonstrates subthreshold transmission with a hand-set eightfold gain on two synapses in 16 histories, each tested with two contact seeds. No native learning, dopamine release or improved choice follows from this result.

Repeat the four 49zzea conditions for both cohorts with `--relay-gain` added. Run 49zzef_live.py. [Replay](49zzef-replay.npz) · [Contacts](49zzef-trials.csv) · [All gates](49zzef-summary.csv) · [Output analysis](49zzeg-gap.md)
