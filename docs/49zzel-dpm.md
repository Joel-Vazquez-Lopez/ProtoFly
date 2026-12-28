# 49zzel · Why are both DPM sources silent?

## Plan before analysis

Trace right 720575940625934094 and left 720575940620975696 separately on the corrected 49zzeb fixed graph. Verify the source identities, model output signs, all positive links to PAM and overlap with 49zzek. Verify absence of plastic incoming edges and check full-contact spike times on all 64 intact trials. Do not equate the model's fixed positive weights with physiological excitation.

For each side replay delayed arrivals from contact onset with v at rest and g zero. Compare signed, positive-only and negative-only inputs and report closest gap or first crossing. Report early and late spike counts. Repeat from 99.9 ms with a neutral state to isolate the late window. Require ≥7/8 LB3c crossings and ≤1/8 LB3d crossings in every cohort and seed set and ≥3/4 correct per panel and initial reward. For each of signed and positive-only late voltage traces without crossings, require mean LB3c advantage ≥0.1 mV with ≥7/8 strict wins and ≥3/4 per initial reward in each set. Rank positive and negative inputs by original bp LB3c mean late contribution with ascending ID ties. Report the top three of each in all sets and test for direct sources passing the 49zzdx four-set count and noise rules.

If the signed condition crosses despite actual silence, verify native state before attributing the failure. If positive-only crosses without selectivity, assess whether any input has reproducible panel information. If neither condition crosses and no contrast survives, deprioritize DPM as a reward route. This is diagnostic only. No added drive.

## Results

Neither DPM fired early or late in any of 64 contacts. Right DPM has 92 positive model links to PAM and left DPM has 108. They reach 43 and 38 missing targets, respectively, including 23 shared. None of their direct inputs passed the four-set source criterion.

| Side | Window | Signed crossings LB3c / LB3d | Positive only | Negative only |
|---|---|---:|---:|---:|
| Right | Contact | 2 / 2 | 32 / 32 | 0 / 0 |
| Right | Late | 4 / 2 | 32 / 32 | 0 / 0 |
| Left | Contact | 0 / 0 | 32 / 32 | 0 / 0 |
| Left | Late | 0 / 1 | 32 / 32 | 0 / 0 |

No condition passed selective crossing or the late voltage criterion. Sets containing crossings are ineligible for the mean voltage test. The four full-contact signed crossings were all at 6.2 ms in the same bs history across panels and seeds. The seven late crossings occurred at 102.2–106.6 ms. These are neutral-state predictions only.

Same-side APL led the inhibitory rankings, with −364.40 mV on the right and −445.97 mV on the left in original bp LB3c late linear decomposition. Leading excitatory contributions were from same-side KCg-m, +1.19 and +1.13 mV individually. These large model contributions are conditional on fixed inputs. [Native state](49zzem-native.md) tests why actual spikes were absent.

Run 49zzel_dpm.py. [Inputs](49zzel-inputs.csv) · [Output coverage](49zzel-outputs.csv) · [Replay](49zzel-replay.npz) · [Source rankings](49zzel-sources.csv) · [Trials](49zzel-trials.csv) · [Summary](49zzel-summary.csv)
