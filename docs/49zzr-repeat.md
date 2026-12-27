# 49zzr · Does the same learned trace give a stable choice?

## Conditional plan before analysis or resampling

If 49zzp fails and 49zzq identifies reader disagreements as dominant, resample their neural responses. If no category dominates and at least one such disagreement exists, run this as an exploratory diagnostic of those cases only. The first nine episodes of histories 0 and 1 were visible at planning. The trace and margin analyses have not run. Do not select by margin size.

Take every scored 49zzq reader error. For each, include the nearest unused correct observation with positive drive in the same history and same intended odour if available, breaking ties by earlier trial index within history. Choose matches in history and trial order. Report missing matches. Hold each pre-choice trace, physical layout, sample order and controller fixed. Reproduce the original two samples exactly using the original seed before attempting two independent new pairs of samples, seeds 493001 + 2 × global zero-based 49zzp row and its successor. Restore the full network before each pair. Require exact KC counts, MBON counts and side estimates on the original seed. Record both fresh decisions and the winner using the average of all three score margins. A tie is a failure. No physical movement, taste or trace update during these probes.

Call an original reader error unstable if at least one fresh decision is correct. Require at least half the errors to be unstable and at least half the originally wrong cases corrected by averaging, with ≥90% of matched successes retained by averaging and at least three examples of each class, before considering repeated sampling in a new live test. Report outcomes separately. Selection on original errors inflates apparent recovery relative to an unselected sample. This is a fixed-state diagnostic, not prospective controller performance.

## Reproduction

The five reader disagreements in 49zzq each had a qualifying matched success. The two workers replay the same network with movement disabled after sampling. Every probe resets the brain, applies the stored trace and generates both odour responses. The comparison uses the score of the intended sample minus the other sample, accounting for presentation order. The fresh draws do not influence any later episode.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --resample
done
.venv/bin/python "$D/49zzr_repeat.py"
```

[Target-oriented margins](49zzr-results.csv) use zero-based row indices into [49zzq](49zzq-errors.csv). [Spike observations](49zzr-counts.npz) are ordered by output row, draw (original, fresh 1, fresh 2), sensory presentation, then inferred side followed by 30 MBON counts. Each consecutive pair of rows contains the original error followed by its matched success.

## Results

All ten original seeds reproduced KC and MBON counts, side estimates and scores exactly within the stated tolerances. Five successful controls were matched without reuse. The right-only reader selected DM1 on at least one fresh draw for 4/5 errors, clearing the instability criterion. **Averaging failed**, correcting 1/5 errors while retaining all 5/5 matched successes. Fresh draws alone were correct on 5/10 error probes and 9/10 matched control probes.

| History and episode | Original target margin | Fresh 1 | Fresh 2 | Mean |
|---|---:|---:|---:|---:|
| 1, episode 6 | −0.071 | +0.153 | +0.553 | +0.212 |
| 1, episode 9 | −0.381 | −0.014 | +0.138 | −0.086 |
| 3, episode 4 | −0.013 | −0.010 | +0.014 | −0.003 |
| 3, episode 6 | −0.102 | −0.114 | −0.113 | −0.110 |
| 3, episode 7 | −0.246 | +0.101 | −0.144 | −0.096 |

The second return error persisted across all three draws. No repeated-observation policy advanced to a live run. [49zzt](49zzt-cross.md) varies layout and presentation at the original seed to distinguish position dependence from sampling variability.
