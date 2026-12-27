# 49zzt · Does the failure follow layout or sample order?

## Plan before analysis and simulation

Four error probes in 49zzr already preclude the averaging gate. Keep the same five errors and their five matched successes. From each original trace and original seed, use a 2 × 2 factorial comparison. The original observation was already reproduced in 49zzr. Rerun the neural samples with first odour exchanged, with left and right sources exchanged, and with both exchanged. Maintain the same weights, inferred-side logic, sample duration and right-side reader. No movement or updates. Seed matching fixes the initial random draw stream but the recurrent network can diverge after different stimuli.

Report each target-oriented margin. For each of the three changes require ≥4/5 original errors corrected and ≥4/5 original successes retained to describe a potential rescue. To identify a consistent spatial or order bias, collapse the 40 observations into ten within-trace contrasts. Average over order when comparing target left versus right and over layout when comparing target first versus second. Require ≥8/10 contrasts with the same strict sign and absolute median contrast ≥0.1 in the score units. Report both axes, including effect direction, and number correct per target position and sample position. Ties are failures. All these cases have DM1 intended. The selected traces are dependent, and neither a true target label nor its side may be used for future live decisions.

## Results

Changing both layout and order reversed all five selected errors without losing a matched success. Changing layout alone corrected four and order alone corrected three. The first two transformations met the rescue threshold. The original cases were selected on error. These numbers cannot predict the benefit of switching either variable in an unselected trial.

| Condition | Original errors now correct | Matched successes retained |
|---|---:|---:|
| Original | 0/5 | 5/5 |
| Exchange order | 3/5 | 5/5 |
| Exchange layout | 4/5 | 5/5 |
| Exchange both | 5/5 | 5/5 |

DM1 on the left won 18/20 versus 14/20 on the right. Eight of ten within-trace left-minus-right contrasts were positive, median +0.160. This met the spatial criterion. DM1 first and second each won 16/20, with five positive and five negative contrasts, median +0.003. The order criterion failed. There were no ties. The persistent return error in history 3 had margins −0.102 originally, −0.125 with order changed, −0.193 with layout changed and +0.151 with both changed. No single main effect explains that observation.

Run after 49zzr. The three additional conditions per trace use 30 new response pairs. [Margins and conditions](49zzt-cross.csv) and [count arrays](49zzt-counts.npz) share row order. See [orientation averaging](49zzu-symmetry.md) and [independent side calibration](49zzv-side.md).

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --cross
done
.venv/bin/python "$D/49zzt_cross.py"
```
