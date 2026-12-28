# 49zzea · Native voltage at the CB0546 boundary

## Plan before recording

Repeat all 64 49zzdh and 49zzdj contacts with the original intact terminals. Passively record v, g and readiness at the 0.1 ms simulation step after group integration at left CB0546 and all six positive PAM endpoints from the selected 49zzdy route. Verify original approaches and exact whole-brain contact times and indices for every window. Require zero CB0546 spikes, verified live weights, 1.8 ms delay and reconstruction to 1e-6 mV from 99.9 ms through 999.9 ms using the measured late initial state and 49zzdz events. Report early peaks and target spikes separately.

For the relay and each endpoint test LB3c minus LB3d mean late voltage ≥0.1 mV, positive in ≥7/8 and ≥3/4 per initial reward, separately in both cohorts with each seed condition. Report closest late LB3c gap and count within 1 mV or crossing, requiring ≥6/8 in each set for near-threshold recruitment. Report detailed contributions from the two CB0542 inputs, other positive inputs, negative inputs and starting state at CB0546. If voltage response replicates without recruitment, ask whether selectively increasing the measured sugar-responsive arrivals could bridge the gap without recruiting LB3d in passive replay before any live edits. Otherwise diagnose the failed gate. No changes to the learner.

## Integrity failure and correction before recording

Both initial workers stopped at setup. The simulator has 75 edges into CB0546 while 49zzdz retained 73. Root 720575940624724458 has weight zero. Root 720575940624117245 has weight −44 and was excluded by the 49zzdx source mask. Inspection of 49j_replay shows that the archive field sources holds 30 MBON targets of modified KC inputs. Their outgoing edges are fixed. The prior source exclusion was overbroad. No contact was scored. Keep the same frozen relay, hypotheses and thresholds. Verify the full live edge list, explicitly include the missing inhibitory train in the reconstruction and audit the earlier screens separately before interpreting the choice of relay.

## Results

All 64 matched intact recordings reproduced the whole-brain contact events. All 75 incoming weights matched. The largest reconstruction error in late voltage or synaptic state was 1.28 × 10⁻¹³ mV. A reader indentation error was fixed before scoring so arrays were copied while the archive was open.

| Cohort and contact seed | Mean CB0546 gain (mV) | LB3c wins | Closest LB3c gap (mV) | Within 1 mV |
|---|---:|---:|---:|---:|
| bp original | 0.376 | 8/8 | 1.168 | 0/8 |
| bp reseeded | 0.392 | 8/8 | 2.935 | 0/8 |
| bs original | 0.444 | 8/8 | 1.235 | 0/8 |
| bs reseeded | 0.487 | 8/8 | 2.674 | 0/8 |

The relay passed the voltage gate in all four sets, including 4/4 per initial reward. It failed recruitment in all four. There were no spikes at the relay or the six left PAM targets at any time. No PAM target passed the voltage criterion in any set. These are 16 histories with paired panels and repeated contact seeds.

Mean LB3c contributions across the four sets ranged from +0.441 to +0.462 mV from right CB0542, +0.300 to +0.315 from left CB0542, +0.686 to +0.785 from other positive inputs, −1.157 to −1.075 from negative inputs and +0.007 to +0.013 from starting state. On LB3d the two CB0542 contributions together stayed below +0.057 mV in each set. Other positive input was stronger on LB3d, and inhibition was stronger on LB3c. The measured contrast therefore survives in voltage but stops before spiking. [Selective gain test](49zzee-gain.md)

Run 49zv_taste.py block zero with `--boundary-voltage --pam-events` for each subtype and cohort as in 49zzdw without the cut. For reseeding replace `--pam-events` with `--contact-noise`. Score with 49zzea_native.py. [Replay](49zzea-replay.npz) · [Contributions](49zzea-effects.csv) · [Early peaks, spikes and late outcomes](49zzea-summary.csv)
