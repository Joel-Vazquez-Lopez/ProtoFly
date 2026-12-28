# 49zzeq · Can the direct input population carry a distributed taste contrast?

## Plan before analysis

Use 49zzep with all direct sources once each. Compare the union, inputs to left PAM, inputs to right PAM, and positive and negative inputs to each side. Sources may overlap groups. Use the same ten 100 ms delayed count bins concatenated by source, with no fitting of time windows, feature scaling or selection. Include the two CB0573 detectors as a separate positive control.

Compute paired LB3c minus LB3d vectors. Learn a direction by averaging the eight original bp differences and score each held-out bs difference by dot product for both original and reseeded contacts. Reverse cohorts with the same rule. Require strictly positive projections for ≥7/8 and ≥3/4 per initial reward and a positive mean in each of the four sets. Report all four with ties failing. These are paired discrimination results, not single-contact decisions.

As a second gate average contact seeds within history and compute cosine similarity between cohort mean differences. Set zero-norm similarities to zero. Use all 65,536 within-history sign swaps with seeds kept together, recomputing the two means. Require one-sided familywise p ≤0.05 against the maximum over the seven input groups for the same sign swaps. Score the control separately. No interpretation if the control fails. This permutation reference assumes exchangeable panel labels within independent histories. Prior screens used these histories, so require fresh histories before deployment. If the population passes while individual inputs fail, localize the distributed effect. Otherwise turn upstream to locate the transition from reproducible to unreliable contrast.

## Results

None of seven direct input groups passed. The full population achieved 6/8 and 7/8 strict paired wins in original and reseeded bp, then 5/8 and 4/8 in bs. Its cross-cohort cosine was 0.0814 with adjusted p = 0.384. The best adjusted p among the input groups was 0.219 for left positive sources. CB0573 passed with 8/8 in every set, cosine 0.9933 and separate p = 0.000275.

These scores compare two matched contacts. The same 16 histories contribute both original and reseeded contacts. The sign reference holds the two seeds together within history. A failure here leaves nonlinear and temporally finer readouts untested.

Run 49zzeq_population.py with the 49zzep replay. [Per-history scores](49zzeq-scores.csv) · [Tests](49zzeq-summary.csv) · [Upstream comparison](49zzer-distance.md)
