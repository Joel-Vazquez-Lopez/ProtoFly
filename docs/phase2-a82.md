# A82 · Do the steering changes produce sustained turns?

## Plan before viewing A80 or A81 body scores

Compare each of A80 boost, A80 feedback and A81 memory with the A72 guard on all 135 development reversals. Reconstruct signed yaw from 50 ms poses. Exclude initial directions, preserve all epochs after a fall and flag them. Verify exact pairing, identical walking and agreement with the archived epoch scores. Keep the original pass rules separate.

Count turns reaching 0.05 rad net yaw, the existing A73 small-angle cutoff. For a stricter diagnostic require the cumulative signed yaw to reach 0.05 rad and stay there at every 50 ms sample through the end for at least three consecutive samples including the last. Record the first sample in that final run and count each sign gain and loss, with transitions into and out of sustained turns. Split by side. These are engineering thresholds, with no claim of biological calibration. A gain in signed yaw can come from reduced opposing movement or additional intended movement. For each sign gain compare changes in total positive yaw and in total negative yaw, with ties reported separately.

Call an improvement consistent only if the arm keeps all 16 upright, gains ≥5 sustained turns, loses no sustained count on either side and improves the sustained count in more histories than it worsens. Report the 95% percentile interval for the mean within-history difference in sustained fraction from 10,000 paired history resamples with seed 682000, using the same indices for each arm. These comparisons share development data. They cannot validate generalization. No tuning or application to the A74 panel.
