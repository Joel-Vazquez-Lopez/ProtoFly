# A60 · Ground contact, thorax motion and a local stabilization reflex

## Plan before analysis or simulation

Use all 16 A57 recordings with the frozen A56 walking and A54 steering decisions. Reproduce A59 Blend in every history and Ramp in 657011 and 657014 to within 1e−7 on poses and sampled upright values. Record ground contact flags and contact force magnitudes for each leg, commanded adhesion, thorax orientation, height and angular speed at 1 ms. Verify available sensors and distinguish detected contacts from commanded stance. These are simulation signals, not measured fly physiology.

### Diagnosis

For each of three previous falls use the first upright component below 0.8. Compare the preceding 50 ms against the same interval across all stable Blend histories. Report mean leg contact count, fraction with fewer than three detected legs, longest contact-free interval, force magnitude, peak angular speed and height change. Report timing of the last walking start, stop and turn reset. Flag a support deficit when the low-contact fraction exceeds the matched median by ≥0.20 and rapid rotation when peak angular speed exceeds twice the matched median. Require ≥2/3 falls for a recurring marker. These three events span just two seeds. Markers do not prove a unique cause.

### Experiment

Test a symmetric feedback rule on Blend, using only the preceding physical sample. Every millisecond define risk as the largest of three clipped terms, (0.95 − up)/0.12, (3 − contacting legs)/3, and (angular speed − 10)/20 in radians per second. Estimate angular speed by shortest quaternion distance over 1 ms. Target a fraction 1 − 0.45 × risk of the trained joint excursion from neutral. Smooth this fraction continuously during walking with a 10 ms exponential time constant. Start at one, freeze the fraction and pose when stopped. Leave gait frequency, steering, adhesion, walking and neural activity unchanged. No balance torque, position reset, cue timing or future samples. This is a hand-set engineering hypothesis.

For each history also run a fixed attenuation control using its feedback trial's mean applied fraction while walking. This offline control isolates whether timing matters versus simply reducing amplitudes. Preserve identical inputs. At most two low-priority workers. Report every outcome. No tuning or default change.

### Pass criteria

Use the ten A59 mechanical thresholds unchanged for the feedback and fixed controls, including uptime at 1 ms, and report A57 validation separately. Require all 16 upright (minimum up ≥0.8), ≥15/16 each physical pauses, final recoveries, strong advances and initial turns, ≥110/135 reversals, ≥80% in each direction, ≥36/48 late turns and ≥90% of A56 median speed. Report upright pauses separately. Require the previous Blend fall to remain upright to claim a rescue. Claim an advantage for feedback timing only if feedback passes all mechanical gates, yields more upright histories than fixed attenuation and matches or beats its reversal total. Check controller calculations, frozen walking and filtered steering independently. This is a development panel. No follow-up.

## Results

**Both reductions kept all 16 Blend histories upright. The test did not establish an advantage for feedback timing.** The feedback candidate rescued 657014 with a minimum upright component of 0.873. The matched fixed reduction reached 0.892 on that history. Each passed six of ten mechanical criteria and four of eleven historical validation criteria. Neither qualifies for promotion.

![Contact, posture and actuator scale in 657014](phase2-a60-contact.png)

### Before the three previous falls

Each row covers the 50 one-millisecond samples immediately preceding the first up value below 0.8. Parentheses show medians over 15 stable Blend histories at the same times. The Ramp comparisons also use stable Blend histories and are not matched for gait phase.

| History | Mean legs in contact | Samples with fewer than 3 legs | Peak angular speed, rad/s | Thorax height change, mm |
|---|---:|---:|---:|---:|
| 657014 Blend | 2.74 (3.36) | 26% (12%) | 49.9 (42.6) | +0.128 (+0.005) |
| 657014 Ramp | 4.68 (3.20) | 0% (14%) | 52.2 (48.1) | +0.238 (−0.001) |
| 657011 Ramp | 2.02 (3.14) | 68% (16%) | 52.0 (56.8) | +0.666 (−0.071) |

No preceding interval had a contact-free sample. Only 657011 Ramp met the support-deficit criterion. None met the rapid-rotation criterion. All three rose before losing balance, an observation without a prespecified height threshold. Instability began 64, 19 and 115 ms after the last walking start respectively. The mean summed contact-force magnitudes were 97.7, 194.3 and 70.9 in simulator units versus 131.0, 128.6 and 121.8. Counts and summed force magnitudes cannot determine whether contact placement and force direction provided stabilizing torque. Three falls from two seeds do not identify a common physical cause.

### Matched movement comparison

| Measure | A59 Blend | Feedback | Fixed reduction |
|---|---:|---:|---:|
| Upright at 1 ms sampling | 15/16 | 16/16 | 16/16 |
| Initial turns | 15/16 | 14/16 | 14/16 |
| Left reversals | 53/67 | 57/67 | 59/67 |
| Right reversals | 55/68 | 54/68 | 52/68 |
| All reversals | 108/135 | 111/135 | 111/135 |
| First three per history | 42/48 | 40/48 | 40/48 |
| Last three per history | 37/48 | 38/48 | 37/48 |
| Strong progress | 15/16 | 16/16 | 16/16 |
| Nominal pauses | 13/16 | 12/16 | 12/16 |
| Upright pauses | 12/16 | 12/16 | 12/16 |
| Final progress | 15/16 | 16/16 | 16/16 |
| Median speed, mm/s | 10.25 | 9.00 | 8.94 |
| Full physical passes | 3/16 | 1/16 | 2/16 |

The median walking scale was 0.870 across histories (range 0.865–0.877). Fixed control uses the walking mean for each recording, so this is not evidence that a universal scale works. The timing advantage test failed. Both conditions missed right-turn accuracy, initial direction, pause and speed thresholds. Feedback reached 87.8% of A56 speed versus the required 90%. The frozen neural commands still yielded 10/16 qualified restarts. Only 657011 passed all physical checks under feedback. Fixed reduction also passed 657012. Both missed pauses in 657003, 657008, 657009 and 657014. The original Blend pause in 657014 reflected inversion. No new controller was adopted.

### Verification and reproduction

All 50 runs finished. The 16 Blend and two Ramp reproductions matched archived sampling within 1e−7. Ramp was used for diagnosis only. Both interventions use Blend. Seven tests across A57–A60 passed. The feedback uses simulated contact flags, orientation and angular speed. Contact force is recorded for analysis only. This hand-designed intervention changes movements from the start of each history, so a rescue cannot be attributed to a particular instant. No follow-up was run.

With PYTHONPATH=src run experiments/06_autonomy/reflex.py using .venv-body/bin/python once per seed 657001–657016. Existing outputs are skipped. Run reflex_report.py and reflex_figure.py using .venv/bin/python and pytest on reflex_checks.py. Sensor arrays include the warmup endpoint and one row per millisecond thereafter. Columns are thorax quaternion (w,x,y,z), height, angular speed, applied scale, six ground contact flags, six contact force magnitudes and six adhesion commands ordered lf, lm, lh, rf, rm, rh. Initial adhesion is a placeholder for the pre-command sample.

[Fall measurements](phase2-a60-falls.csv) · [Histories](phase2-a60-histories.csv) · [Reversals](phase2-a60-epochs.csv) · [Criteria](phase2-a60-gates.csv)

Archived traces for [Blend](phase2-a60-blend.npz), [Ramp](phase2-a60-ramp.npz), [feedback](phase2-a60-feedback.npz) and [fixed control](phase2-a60-fixed.npz).
