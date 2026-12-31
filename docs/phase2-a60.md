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
