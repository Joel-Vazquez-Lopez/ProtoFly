# 49zy · Can KC activity support cross-side recognition?

## Plan before analysis

49zt confused a change of side with a change of odour. Before altering the live circuit, test one linear correction. Estimate mean KC counts for each perceived side on the six historical 49za half-strength baseline seeds. Infer perceived side from the sign of mean left versus right annotated olfactory ORN counts, left on ties. Use no odour or reward labels to estimate the means. Subtract the corresponding mean from each new KC count vector. This is a fixed engineering calibration. Use all KCs with at least one nonzero connection onto the 30 previously specified target MBONs. Evaluate on the disjoint 49zl/49zq baseline records used in 49zt. These outcomes have been used for development before and do not constitute fresh confirmation.

Compare the following with a common downstream test. Raw connected KC counts, counts minus the global calibration mean and counts minus the inferred-side mean. For each of 80 held-out single observations compare its cosine similarity to the two opposite-side observations in the other bank at the next index modulo ten. Require ≥90% correct and ≥80% within each source × odour combination, ties fail. Report side inference accuracy, identity wins and margin. Then use each representation with the exact 49zw accumulating rule and same physical schedules. Require all 49zw absolute behavioural gates and at least 25 percentage points over the paired no-learning late reversal baseline. No requirement to beat pooled ORN scores. Report all three versions. Do not treat linear recoverability as synaptic plasticity or use true test sides for correction.

### Additional diagnostic after viewing primary recognition

All three representations scored 80/80 when both comparison options were on the opposite side. This tests identity information across sides but differs from the actual two-source arrangement. Before scoring the more difficult contrast, specify a second calculation using the same paired records. Compare the same odour on the opposite side to the other odour on the original side. Use the same thresholds and report separately. This matches the distractor placement in 49zt. No refitting or replacement of the primary metric.

## Results

The first physical launch stopped before any episode because the new arm list was undefined. After correcting that implementation error the same schedules ran. The calibration inferred 24/24 training sides correctly and 80/80 test sides correctly. There were 5,068 connected KCs.

| Representation | Both alternatives on opposite side | Other odour on familiar side | Mean margin in latter test |
|---|---:|---:|---:|
| Raw | 80/80 | 23/80 | −0.008 |
| Global subtraction | 80/80 | 27/80 | −0.089 |
| Side subtraction | 80/80 | 80/80 | +1.411 |

[Recognition margins](49zy-recognition.csv) show that the distractor placement matters. All three passed the primary recognition and behavioural gates. The extra recognition test passed only with side subtraction. It cannot be used to claim that side subtraction is essential for the accumulating choice task.

[Raw](49zy-raw-summary.csv) and [global](49zy-global-summary.csv) had identical aggregate scores. They reached 95% acquisition, 95% after omission, 100% recovery by switch + 2, 96.875% late reversal and 92.5% during stable contingencies. [Side-centred](49zy-side-summary.csv) achieved 97.5%, 95%, 95%, 96.875% and 97.5% respectively. All three missed the first two reversal trials, had a minimum of 96.25% late success across initial assignments and 42 timeouts. Never updating gave 48.75% late. Minimum upright was 0.905. Each reused 40 paths. Global subtraction cancels out of the signed contrast and two-option score difference. The choice algorithm uses both options and several encounters, unlike one-vector recognition.

Run 49zy_kc.py with prepare, simulate and report in sequence using the body environment only for simulate. See the [raw](49zy-raw-trials.csv), [global](49zy-global-trials.csv) and [side](49zy-side-trials.csv) episode files.
