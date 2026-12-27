# 49zzn · Withhold the memory update for uncertain taste

## Plan before analysis

49zzl episode 6 in the DM1-first arm produced 18 spikes without sugar. This disqualifies 17 as a binary taste threshold. The 25 spikes on a rewarded contact in 49zzh also show the risk of treating every count below 30 as definitive negative evidence. Compare the original 30 rule, the rejected 17 rule and a third option. On counts from 17 through 29 inclusive, keep the previous trace exactly, with no decay or update. All other events use the 30 rule. This is an engineering response to known errors. It cannot change which patch was reached before a taste observation.

Evaluate on the recorded 49zzf, 49zzh and 49zzl histories at 4×. First reconstruct every original 49zzf and 49zzh fractional drive margin to 1e-7. Save all 72 trial margins and counts. Report the number of skipped sugar and non-sugar contacts. Require ≥90% classified overall with no mistakes among classified contacts, recovery of the fresh DM4-first episode 12 positive drive margin, no decrease in intended drive winners in any cohort in the 11-trial window, all four omission and return drive winners per cohort and no delay in first positive drive after either reversal in any cohort (missing counts as later than episode 12). Ties fail. If it passes it is eligible only for a prospective test. Do not equate this replay with new physical choices or a fix for weak spike transmission.

## Results

The uncertainty rule passed this retrospective screen. It classified 70/72 contacts (97.2%) without error and skipped exactly two. One was rewarded (25 spikes in 49zzh), one empty (18 in 49zzl). The original drive calculations agreed within tolerance. The candidate changed the fresh DM4-first final margin from −0.0724 to +0.0880. Withholding that update preserved evidence already present before the weak taste response.

| Cohort | Window winners at 30 / 17 / uncertain | First positive drive after switch for the two histories, all three rules |
|---|---|---|
| 49zzf | 11 / 11 / 11 | 10 and 11 |
| 49zzh | 10 / 11 / 11 | 10 and 11 |
| 49zzl | 11 / 11 / 11 | 9 and 11 |

All rules gave 4/4 positive omission and return drive margins in each cohort. That already held for the failed live returns. The new rule cannot correct the spike reader by itself. The interval was motivated by observed errors, and its performance is conditional on the original choices and KC activity.

Run `.venv/bin/python experiments/05_learning/49zzn_uncertain.py` after 49zzl and 49zzj. [All 72 observations](49zzn-uncertain.csv) · [Additional right-reader replay arrays](49zzj-49zzl.npz).
