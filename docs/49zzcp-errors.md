# 49zzcp · Are the two delayed choices downstream of taste errors?

## Plan before analysis

Reaudit all 156 archived 49zzco trials. Report every taste error with actual stimulus, CB0573 counts, arm, history and offset. For each +2 move decision list prior errors from that history's prefix and move through +1 only. Replay the memory rule on recorded observations with the correct stimulus sign instead of the detector sign, including prefix contacts. Require bitwise trace agreement before the first error. Record norm of trace difference at +2 and the target margin. Report placement and order.

A taste error is a candidate explanation only if it precedes the failed choice on the same path and changes the +2 trace. If neither failure qualifies, rule out misclassification as a cause of those delays. If one qualifies, require a separately planned neural intervention before causal claims. Frozen observations cannot establish counterfactual behaviour. No threshold adjustment.

## Results

The two errors were both false sugar detections in the move arm at +1. History 5 (seed 506609) gave MN9 16 and history 7 (506811) gave 13. Both received stimulus 2 at DM4 and both produced exactly one CB0573 spike per side. The hand-set bilateral rule reinforced the previous target. Each trace differed by norm 2 from the sign-corrected replay at +2. All six successful cases had zero discrepancy.

The failed DM1 margins were −0.03312 on the left sampled first and −0.05011 on the right sampled second. Both qualify for [controlled replay](49zzcq-correction.md). Run `.venv/bin/python experiments/05_learning/49zzcp_errors.py` for the [trace comparison](49zzcp-traces.csv).
