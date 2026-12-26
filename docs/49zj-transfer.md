# 49zj · Does the frozen response generalise to half intensity?

## Plan before applying the classifiers

Use the six existing half-strength 49za seeds, all 72 neural observations. These seeds were excluded from fitting, but their earlier results are known. This is a retrospective stress test. Apply the exact selected 49zh direct readout and descending side weights with no recalibration. Require both classifiers to score ≥44/48 on assignments, ≥5/6 in every assignment × stimulus and ≥22/24 at baseline. Require ≥5/6 correct paired match switches per stimulus and increasing mean match score for all six seeds. If any gate fails do not run the gait. Otherwise run the same 49zi physical and distance gates with counts scaled to ≥5/6 per stimulus and ≥6/6 seed averages. No tuning.

## Result

Failed. Side passed 48/48 and 24/24 at baseline. Match reached 41/48 and 22/24 at baseline. All six seed means increased, but switches were 6/6 and 4/6 for DM1 left and right, 4/6 and 5/6 for DM4 left and right. No body replay. Run `.venv/bin/python experiments/05_learning/49zj_transfer.py` to recreate [all scores](49zj-scores.csv).
