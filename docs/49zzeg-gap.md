# 49zzeg · How much of the PAM contrast comes through CB0546?

## Plan before analysis

Use the 64 completed 49zzef contacts and matched intact 49zzea recordings. Verify the six fixed output weights against 49zzeb, require zero endpoint spikes, and compare the first direct effect after the verified relay spike and 1.8 ms delay against measured voltage to 1e-6 mV. Require no earlier endpoint divergence or change on silent controls. Superpose the exact linear kernel on all recorded relay events. Remove this contribution from measured voltage with all other inputs fixed. Report average direct contribution, residual contrast versus LB3d, and residual difference from native LB3c. Apply the same 0.1 mV, 7/8 and 3/4 per initial reward voltage criterion to residuals in all four sets. Report closest late LB3c threshold gap and fraction within 1 mV. Require ≥6/8 near threshold per set for near recruitment.

Bound the additional gain needed to make each direct output recruit its endpoint under fixed inputs. Evaluate 1, 2, 4, 8, 16, 32 and 64 times the native output, with 49zzef input amplification unchanged. Require ≥7/8 LB3c crossings and ≤1/8 LB3d in every set, ≥3/4 correct per panel and initial reward. Select the lowest passing multiplier among endpoints that passed all four live voltage gates, breaking ties by larger minimum voltage contrast then smaller root. These are first crossings only. If the required gain exceeds fourfold, prioritize testing how much the unmodified model can supply via convergent inputs before further amplification. No adopted weights or behavioral claim.

## Results

The first direct effect matched to 1.01 × 10⁻¹⁴ mV. No earlier divergence was detected. Mean direct contributions ranged from +0.104 to +0.159 mV across targets and sets. After subtracting them, residual panel differences ranged from −0.0212 to +0.0245 mV. No residual passed in any set. Changes relative to native LB3c after subtraction ranged from −0.0309 to +0.0208 mV. This subtraction holds recurrent arrivals fixed.

None of the six endpoints came within 1 mV. Their closest LB3c gaps ranged from 7.575 to 9.709 mV. No endpoint passed at 16× or below. Four passed at 32× and all six at 64×. Among the three voltage responders, PAM01 720575940625683716 ranked first at 32× by minimum voltage gain (0.139 mV). This would require a second large artificial gain on top of the first. We left the outputs unchanged and tested [native convergence](49zzeh-convergence.md).

Run 49zzeg_gap.py. [Per-history decomposition](49zzeg-trials.csv) · [Gain tests](49zzeg-summary.csv)
