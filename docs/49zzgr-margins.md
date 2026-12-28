# 49zzgr · Decision margins after one contact

## Plan before margin analysis

Use the 16 fresh 49zzgq histories. Compare rewarded-minus-alternative scores for each single and joint freeze against the 12-target baseline and the joint freeze against each single. Test mean paired margin loss by all 65,536 within-history sign swaps, two-sided. Adjust across the five planned contrasts with Bonferroni. Require a positive mean loss, ≥12/16 strictly positive losses, ≥5/8 per initial reward and adjusted p ≤0.05. Report the two initial reward groups separately and report means by first contact reward receipt, without threshold selection or additional tests. This is exploratory after inspecting choices.

For the joint versus baseline contrast decompose the mean loss into the two right MBON07 terms, other MBONs and KC totals. Check exact reconstruction within 1e-7. Report whether replacing both terms alone at fixed spikes yields ≥15/16 correct and no new losses. This tests reader sensitivity and does not establish rescue in live dynamics.

## Results · joint freeze reduced the rewarded odour's score advantage

The mean rewarded-minus-other score fell from 0.069636 to 0.027865. The joint freeze reduced the margin in 15/16 histories, seven of eight for DM1 and all eight for DM4. The mean paired loss was 0.041771 (DM1 0.027370, DM4 0.056171). The two-sided sign-swap p was 0.000946 and the adjusted value was 0.00473. This was the only comparison meeting all criteria. The second freeze versus joint contrast reached adjusted p = 0.04944 but only 11/16 strict losses, four for DM1. The swaps assume exchangeability under the null.

The first MBON07 contributed +0.033480 to the mean loss and the second +0.017369. Other MBONs contributed −0.008887 and KC totals −0.000191. Replacing just the pair's recorded score contributions with their baseline values yielded 16/16 correct without a new loss. This substitution cannot predict recurrent behavior. These margin tests were planned after seeing the choices. The decision margin is an engineered score in arbitrary units, not an estimate of confidence.

Next test whether restricting plasticity to just these two targets preserves the one-contact effect on independent seeds. That would address sufficiency within the engineered model. It would leave the native reward and downstream action mechanisms open.

Run 49zzgr_margins.py with the 49zzgq replay. [Five contrasts](49zzgr-summary.csv) · [Per-history terms](49zzgr-terms.csv)
