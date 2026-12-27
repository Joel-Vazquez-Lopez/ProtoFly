# 49zzaf · Does retaining more memory help after an empty contact?

## Plan before fresh draws

Use all eight stored 49zzw histories. Keep layout and presentation order fixed at episode 6 and the first move-branch decision after the switch (+1). Use two new matched neural draws per state, seed 4960000 + 100 × zero-based history + 10 × context (return 0, move 1) + draw (0 or 1). Do not pool the discovery draws. These are repeated measurements of eight histories. Reset the brain between probes. No physical contact or memory write during testing.

At returns compare the pre-contact trace held unchanged, 0.6 decay alone, recorded trace, and a candidate retaining 1.0 instead of 0.6 on negative taste while still applying the signed update. At move +1 compare recorded and candidate. Use the actual fork taste, even when the initial choice already found the moved reward. Keep positive updates unchanged. Check every original trace from KC counts, taste and previous trace. Verify matched scores from the fixed right MBON coefficients within 1e-7. The candidate uses only sensed taste. The comparison changes one update and cannot predict cumulative behaviour.

Call decay consistently harmful if mean decay-minus-hold target margin is negative in at least 6/8 histories including 3/4 per initial reward and loses at least two net decisions in 16 draws. Report whether both fresh draws repeat the specific hold-correct to decay-wrong reversal in history 3. Report the signed update effect separately.

Advance the candidate only with at least two additional correct returns, no loss per intended odour on either task, no loss on move +1 among negative contacts, and better mean return margin in at least 6/8 histories. Ties in target margin fail. Report per-history margins and all counts. If rejected, retain the live rule. Next test an independently calibrated spike reader on matched states before spending further physical runs on a change.

## Results

**Reject increased retention.** All 16 starting states reconstructed exactly. The 96 neural probes used 32 new seeds and eight previously observed histories. These comparisons stop before walking. Counts are intended decisions, with two draws per history.

| Situation | Recorded rule | Retain 1.0 after negative taste |
|---|---:|---:|
| Return to DM1 | 7/8 | 5/8 |
| Return to DM4 | 8/8 | 8/8 |
| Switch to DM1 | 3/8 | 0/8 |
| Switch to DM4 | 7/8 | 4/8 |
| Switch following negative taste, both odours | 7/12 | 1/12 |

Holding memory unchanged gave 14/16 returns. Decay alone gave 15/16, with smaller mean margins in only 3/8 histories (one initially DM1, two DM4). History 3 had positive hold margins (+0.380, +0.237) and positive decay margins (+0.483, +0.393). Neither draw repeated the reversal from [49zzae](49zzae-omission.md). The signed outcome update reduced 11/16 return margins, lowering their mean from +0.475 to +0.314 with the same overall score of 15/16. The candidate improved mean return margin in 4/8 histories. Its higher pooled mean (+0.434) concealed fewer correct decisions. Four positive-taste switch draws received identical traces and reproduced identical counts between policies.

[Individual draws](49zzaf-results.csv) · [Return means](49zzaf-history.csv) · [Spike counts](49zzaf-counts.npz). Context 0 is return, 1 is move +1. Sugar 0 means DM1 and 1 means DM4. The negative flag describes the preceding contact. The diag array stores inferred side followed by 30 MBON counts for each of the two samples. Histories in files start at zero.

Run after 49zzw with its local archives and calibration files.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --retention
done
.venv/bin/python "$D/49zzaf_retention.py"
```
