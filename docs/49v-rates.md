# 49v · Does a spike-count trace preserve identity in the strong blend?

## Plan before analysis

49t met both neural steering gates but lost specificity under the 10-point input criterion. The binary rule treats a cell that fires once like one that fires many times. Test one rate-sensitive alternative, keeping the 49r and 49t recordings, exact training order, splits, input proxy and reward assignments. This exploratory comparison reuses outcomes already seen. A pass would require independent replication before selecting this rule for a brain simulation.

For each KC sum spikes on rewarded trials (R) and on omission trials (U). Let x = max(R−U, 0) / (R+U+1), then apply depression fraction 1−exp(−3x). Both sums can be maintained locally with the same direct reward bit. The pseudocount of one, gain three, linear exponent and delayed expression are hand-set. This changes normalisation and curvature along with the activity representation, so a difference cannot be attributed to spike counts alone.

Apply the original [49r](49r-mixture.md) thresholds unchanged, including a mean rewarded gap ≥10 points and 6/6 positive pairs per assignment. Also require the [49u](49u-controls.md) worst balanced gap <5 points, margin ≥5 points and positive consistent gaps on each side. Report average input removal for both odours under both assignments, the held-out gaps and all balanced controls. Require all checks on 49t for recovery. No new sensory settings, reward labels at test, weight sweep or claim of learned behaviour.
