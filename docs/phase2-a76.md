# A76 · Why does leftward command fail to become leftward yaw?

## Plan before analysis

Use only A72 guard development data. A73 labelled 11 left misses with positive filtered walking command. Split their 50 ms yaw into held pose, walking with opposing or zero endpoint command, and walking with supportive endpoint command. Track both actual and signed yaw, steering magnitude, first window after rest, tripod phase and whether guard fired. Attribute each miss first to absent positive yaw during supportive walking, then to opposing/zero walking if summed walking yaw ≤0, otherwise to stop drift. Label this a recurring limitation if at least six of eleven share the category. Separately count opportunities with one or fewer positive walking samples and/or summed supportive command under one normalized window.

For walking only, compare actual yaw for positive and negative turns by matched absolute endpoint bands (0.05–0.25, 0.25–0.5, 0.5–0.75, 0.75–1.0), phase (0 or 50 ms) and restart status. Restrict to strong odour windows and exclude magnitudes <0.05. Flag directional bias if at least two thirds of comparable strata with ≥10 observations per sign have a lower median command-aligned yaw for positive commands. Report sparsity. This is diagnostic only. The endpoint approximation misses within-window steering. No holdout data or follow-up changes to A75.

## Results

Six of eleven left misses had nonpositive net yaw even during supportive walking, meeting the recurring criterion. In the other five, opposite or zero command windows outweighed supportive yaw. Held-pose drift was never the first failing category. Only two misses had ≤1 supportive sample, the same two with supportive sums below one.

Six of eight comparable strata had lower leftward median aligned yaw. All eight were continuous walking. No restart stratum met the count threshold. In the 0.25–0.5 band, phase 0 gave −0.045 rad left versus +0.045 aligned right while phase 50 gave +0.052 and +0.042. The pattern depends on gait phase and magnitude. It cannot establish an anatomical bias or justify a constant unilateral gain.

[Window contributions](phase2-a76-windows.csv) · [Eleven misses](phase2-a76-misses.csv) · [Strata](phase2-a76-bands.csv) · [Analysis](../experiments/06_autonomy/yaw_transfer.py)
