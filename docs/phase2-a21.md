# A21 · Physical trajectory with calibrated steering

## Plan before simulation

Replay both A02 histories for 60 s using the same body, gait, walking windows, neutral posture and turn filter as A03. Change only the target via A20 with zero external sensory events. Use the verified A03 originals as controls. Require each trajectory finite, upright ≥0.8, clocks matched within 1e-7 s, filter agreement within 1e-8, ≥80% reduction in absolute net rotations, ≥70% retained path length and ≥2× displacement relative to its original. Also report total absolute heading change and XY span to detect cancelling loops. Do not equate wider movement with biological validation.
