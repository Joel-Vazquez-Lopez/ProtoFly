# 49zzgl · First decision changes under the live freeze

## Plan before analysis

Use 49zzgj and 49zzgk. For each history and arm, follow its prefix and branch in order. Require earlier choices, source contacts, delivered panels and two-spike feedback signs to agree exactly before the first differing choice. Deduplicate prefix trials shared across arms. Report repeated first decisions sharing a seed explicitly. Count one earliest event per history for the main diagnostic, breaking offset ties by archive row order. Check that tied rows at the earliest offset have identical scores before counting them once. Report histories without splits.

On the first differing choice substitute only the original right MBON07 contribution, leaving all other recorded terms fixed. Compare to substituting KC totals only or all remaining MBONs only. Require a strict restored original margin in ≥6/8 histories and ≥3/4 per initial reward, counting unchanged histories as no restoration. Report the first change in the leading cell's contribution relative to the original score, the number of differing incoming trace elements and the episode-two outcome. These are exploratory checks after seeing the live outcomes. A fixed-score restoration cannot identify a causal pathway through later trials.

## Results · candidate term restored all seven changed histories

Episode two remained correct in every history. Earlier choices, contacts, stimulus labels and feedback signs agreed through the decision preceding each split. Seven histories changed choice at least once. History 3 did not. The nine branch-level events include two identical history 4 decisions at seed 516509 in move and omission, counted once in the main comparison. The stay branch in the same history split later. Four histories first changed in the stable prefix.

For each history's earliest split, the original right MBON07 contribution was larger in the direction of the original choice by 0.03182 to 0.10608. Substitution restored 4/4 initial DM1 and 3/4 initial DM4 choices, including the unchanged history as a non-restoration. KC terms restored 2/8 and all other MBON terms 5/8. Only the candidate passed. At the earliest split in archive order the margin moved from +0.082913 to −0.002030. Substituting the candidate gave +0.045704.

At those earliest decisions 441–495 incoming trace entries already differed, despite matching feedback histories. The live intervention altered subsequent observations. Restoring one score term in replay cannot demonstrate that it would rescue the later trajectory. Next compare a different right MBON07 with similar input coverage under the same live restriction before interpreting cell specificity.

Run 49zzgl_first.py. [First changes](49zzgl-events.csv) · [Gates](49zzgl-summary.csv)
