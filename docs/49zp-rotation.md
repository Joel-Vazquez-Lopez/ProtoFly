# 49zp · Isolate the effect of changing response draws

## Plan before analysis

49zn changed both geometry and draw schedule. Return to the exact 49zm symmetric layout with only the draw schedule changed. Rotate starting indices exactly as 49zn for both live and blind samples. The frozen control reuses the initial neural observation throughout, as in 49zm. Require all original 49zm criteria and recovery of at least two of the three original timeout cases, no new timeouts and no new wrong contacts. Compare paired outcomes by starting index, layout and reward. The same ten overlapping sequences cannot support an independent confirmation or repair the original neural gate.

## Results

[All three timeouts recovered](49zp-rotate.csv), with no new timeout or wrong contact. Live reached 40/40 correct at a median 1.35 s. Blind gave 8 correct, 8 wrong and 24 timeouts. All frozen trajectories reproduced their original summary rows and timed out. Both layouts switched for all ten starting indices. Minimum upright score was 0.904. The schedule can change outcomes in the same geometry. The ten cyclic sequences overlap and reuse the same observations.

Run `PYTHONPATH=src .venv-body/bin/python experiments/05_learning/49zp_rotate.py` and then `.venv/bin/python experiments/05_learning/49zp_rotate.py --report` after 49zm.
