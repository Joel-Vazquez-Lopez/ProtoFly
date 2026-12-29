# A21 · Physical trajectory with calibrated steering

## Plan before simulation

Replay both A02 histories for 60 s using the same body, gait, walking windows, neutral posture and turn filter as A03. Change only the target via A20 with zero external sensory events. Use the verified A03 originals as controls. Require each trajectory finite, upright ≥0.8, clocks matched within 1e-7 s, filter agreement within 1e-8, ≥80% reduction in absolute net rotations, ≥70% retained path length and ≥2× displacement relative to its original. Also report total absolute heading change and XY span to detect cancelling loops. Do not equate wider movement with biological validation.

## Results

All integrity checks passed. Net turns went from +18.35 and +18.14 to −3.23 and −4.11. The second history missed the 80% reduction rule (77.3%). Paths lengthened from 629/632 mm to 1,084/1,082 mm, displacement rose from 18.3/15.5 to 215.3/80.2 mm and absolute heading change fell from 18.8/18.4 to 11.2/11.2 rotations. Both showed residual right drift. This is a partial result. The raw rows are references.

[Physical measurements](phase2-a21-summary.csv)
