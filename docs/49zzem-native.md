# 49zzem · Does native DPM state prevent the neutral crossings?

## Plan before recording

Repeat all 64 intact 49zzea contacts with passive DPM voltage, synaptic state and readiness monitors at 0.1 ms. Require exact whole-brain contact times and identities, both DPMs silent and ready throughout, and exact nonzero live weights up to 1e-8 mV. Match 49zzel late signed input from measured 99.9 ms state to measured voltage and synaptic state through 999.9 ms to 1e-6 mV. For the contact replay reconstruct the first 1.8 ms of pending drive directly from measured state differences, then use measured contact arrivals. Show the difference at every neutral crossing and require initial state plus pending arrivals to explain all false crossings to 1e-6 mV.

Separate left and right, report early peaks, late mean voltage and closest gap by panel and set. Require ≥6/8 LB3c peaks within 1 mV in every set for near recruitment. Test both directions of late mean voltage change with ≥0.1 mV magnitude and ≥7/8 strict paired wins with ≥3/4 per initial reward in each set. Report same-side APL contributions, other inhibition and positive contributions. If native voltage lacks replicated contrast, determine whether any fixed reduction of APL input could discriminate across all sets before considering any intervention. Diagnostic only. No added drive.

## Results

All 64 recordings reproduced the original whole-brain contact events with both DPM cells ready and silent throughout. Live input weights matched. The largest voltage or synaptic-state reconstruction error was below 9 × 10⁻¹¹ mV in both windows. The 64 recordings use 16 histories, two panels and two contact seeds. They are repeated measurements.

**Neutral starts explained the 11 false crossings.** The four early predictions all came from a single history at 6.2 ms. Its neutral prediction was −44.785 mV, with −230.775 mV from starting state and −37.695 mV from pending arrivals, giving −313.255 mV. Pending arrivals in the first 1.8 ms are inferred from the measured state transitions. The seven late predictions missed starting-state contributions of −268.707 to −410.828 mV. The crossing table shows each comparison.

| Side and panel | Highest early voltage | Mean late voltage | Closest late gap | State | Excitation | Same-side APL | Other inhibition |
|---|---:|---:|---:|---:|---:|---:|---:|
| Right LB3c | −213.42 | −346.73 | 185.39 | −8.30 | +85.15 | −365.40 | −6.18 |
| Right LB3d | −219.80 | −348.56 | 181.16 | −8.18 | +84.25 | −366.47 | −6.16 |
| Left LB3c | −386.96 | −473.90 | 315.39 | −11.34 | +41.21 | −442.07 | −9.70 |
| Left LB3d | −388.28 | −472.13 | 321.60 | −11.62 | +41.50 | −440.30 | −9.71 |

All entries are simulated mV. Mean contributions add to the −52 mV resting potential, subject to rounding. These extreme voltages expose the scale of unbounded additive inhibition in this model. They cannot establish physiological DPM voltages or the biological necessity of APL.

Neither side approached the 1 mV gate in any set. Right DPM passed the positive voltage criterion in original bs alone (7/8, +4.116 mV), falling to 5/8 on contact reseeding. Left DPM passed neither direction. The result gives no replicated DPM reward contrast. The next decision is whether any fixed reduction in the APL contribution could separate panels in conditional replay before making a live intervention. The learner and circuit defaults remain unchanged.

Run 49zv_taste.py block zero with `--boundary-voltage --dpm-voltage --pam-events --subtype LB3c`, repeat with LB3d, and repeat both with `--subtype-replication`. Replace `--pam-events` with `--contact-noise` for the reseeded set. Score with 49zzem_native.py. [State replay](49zzem-replay.npz) · [Contributions](49zzem-trials.csv) · [False crossings](49zzem-crossings.csv) · [Gates](49zzem-summary.csv)
