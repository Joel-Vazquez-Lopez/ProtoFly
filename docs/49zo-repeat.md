# 49zo · Can repeated sampling correct the weak-signal errors?

## Diagnostic plan after the fresh per-sample gate failed

The fresh 49zl low-intensity match gate failed specifically for left DM4. Before examining the individual errors or trial trajectories, test a fixed integration rule. Take three different response draws for the same sensory state, using consecutive seed indices modulo ten. Average the three continuous match scores and the three side scores before applying the existing zero thresholds. Use the first draw's walking windows. No coefficient or threshold changes. For each draw report the weak condition's scores under both assignments to identify threshold versus separation errors.

Apply the same decoder thresholds at both intensities to all ten cyclic starting indices. If the integrated score passes, repeat both physical tasks under this rule, using a fixed triplet per starting index and all original controls. Apply the 49zl and 49zm thresholds without modification. If the neural gate fails, report that failure without additional tuning or physical replay. The triplets overlap and reuse the records that motivated the test. This is diagnostic only. It cannot replace independent confirmation.

## Results · 26 December 2026

[Single and integrated left DM4 scores](49zo-scores.csv) show reversals in both directions. Single samples 2, 3 and 8 had positive opposite and negative matched scores. Triplets starting at 1 and 2 still reversed. Averaging reached the required 8/10 correct switches, with 76/80 assignment observations and 40/40 baselines correct at half strength. Other combinations gave 10/10 switches and all seed averages rose. Full strength and side scores at both intensities were perfect.

[Single-source](49zl-triple.csv) passed with 40/40 contacts, 0/40 in each control, ten seed wins and minimum upright 0.909. Minimum per-condition gains over opposite, blind and frozen were 5.30, 5.79 and 5.23 mm. [Choice](49zm-triple.csv) produced 40/40 correct first contacts with a median time of 1.325 s. Both layouts switched correctly at all ten starting indices. Blind was 12 correct, 12 wrong, 16 timeouts. Frozen timed out throughout. The triplet layout differs only in the scores. It does not collect new evidence about the prevalence of these errors.

Run after 49zl from the root with the same environments.

```sh
export PYTHONPATH=src
D=experiments/05_learning
.venv/bin/python "$D/49zo_repeat.py"
for task in single choice; do
  .venv-body/bin/python "$D/49zo_body.py" "$task"
  .venv/bin/python "$D/49zo_body.py" "$task" --report
done
```
