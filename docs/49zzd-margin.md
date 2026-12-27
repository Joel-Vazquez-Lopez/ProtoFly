# 49zzd · What overcomes baseline preference?

## Plan before analysis

The first live logs already show errors on DM1 acquisition. Test whether the 49zzc history shifts activity in the right direction even when the absolute choice is wrong. Use the same frozen coefficients. Reconstruct the score of the intended sample minus its competitor and subtract that margin on the matching no-update path. Positive change means improved evidence. Report every episode by schedule, including omission and reversal. Split the acquisition (2–4) and stable reversal (switch + 2 onward) window by intended odour. Call a history effect consistent only with positive changes on ≥9/11 window trials and ≥4 per odour. Count errors despite a positive shift separately from reversals of sign against the intended reward. Check whether physical contact matches choice throughout.

Also measure discrimination without the shared bias. On the ten episodes from 2 through 12 where the two histories have opposite intended rewards, compare their DM1-minus-DM4 scores. Exclude the two switch episodes (8 has identical targets and 9 is a new switch). This leaves nine pairs. Require correct ordering in ≥8/9. This uses counterfactual data unavailable to the fly. Neither subtraction nor cross-history ordering is an admissible controller. If discrimination succeeds but raw choice fails, test a bias-resistant reader. Otherwise investigate the magnitude and consistency of the synaptic effect before further policy changes.

## Results

Both criteria passed. History improved the target margin on 10/11 acquisition and late trials (DM1 5/5, DM4 5/6). All three errors in these windows were DM1 targets with improved evidence. Their final margins were −0.043 and −0.014 in acquisition and −0.123 on the last episode. The only negative shift in the window left the choice correct. No correct control choice became incorrect there. Paired history ordering was correct in 9/9 comparisons. The body reached the selected patch on all 36 paths.

This separates a detectable effect of past contacts from reliable choice. The control favoured DM4 on all of the first eight episodes. Correcting with matched no-update observations would require unavailable information. For [all margins](49zzd-margin.csv), run `.venv/bin/python experiments/05_learning/49zzd_margin.py` after 49zzc. The paired column repeats a single contrast across its two contributing rows.
