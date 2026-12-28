# 49zzcm · Cost of switching immediately after one miss

## Plan before analysis

Use the audited proxy trials in 49zzch and 49zzci separately, followed by the carried second reversal in 49zzcj. Compare only first misses at hidden moves and scheduled omissions where the previous target was reached with no bilateral sugar detection. Require unchanged reward and a return trial after omission. Exclude timeouts, report counts, verify no bilateral signal and score the next observed choice. Inspect both initial rewards. Count first misses reached on the other odour separately. Do not mix stay controls into the comparison.

Compare the actual next choice against two deterministic decision rules applied to those same events, always repeat or always switch the contacted odour. Use intended choice only, no simulated walking. Require all eligible events to be scored. A switch rule is a candidate only if it improves next-choice reversal accuracy by at least two per cohort with no decrease on omission returns in either original cohort. Separately compute the exact upper bound on correct choices for a rule that sees only the contacted odour identity and binary taste at the miss, by summing majority labels per contacted identity within each original cohort. If the bound precludes both perfect returns and perfect adaptation, retain current dynamics and plan a test with independent hidden omissions. Do not infer a bound for rules with access to memory, timing or stimulus history.

## Results

All 40 events were eligible. No timeouts or contacts at the other source occurred. Always switching failed the return gate.

| Cohort | Observed next choice after move, initial DM1 / DM4 | After omission, initial DM1 / DM4 | Best contact and binary taste only |
|---|---|---|---|
| 49zzch | 2/4 and 4/4 | 4/4 and 4/4 | 8/16 |
| 49zzci | 2/4 and 2/4 | 4/4 and 3/4 | 8/16 |
| 49zzcj | 0/4 and 0/4 | No omission arm | 8/8 on moves only |

Always switching would recover all eight moves per cohort but lose every omission return. Always repeating reverses those outcomes. In each original cohort each contacted odour had four repeat and four switch targets after a negative binary signal. The actual reader had access to earlier experience and a new pair of samples. Its performance exceeds the restricted bound. Timing differed between moves and omissions. [49zzcn](49zzcn-hidden.md) matches them exactly.

Run `.venv/bin/python experiments/05_learning/49zzcm_omission.py`. [Event records](49zzcm-events.csv)
