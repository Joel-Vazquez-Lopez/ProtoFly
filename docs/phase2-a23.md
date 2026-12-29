# A23 · Estimate a body trim from independent control conditions

## Plan before analysis and simulation

Use only A03 mechanics controls to estimate one constant trim. For each A02 history compute minus net rotations at zero target divided by the slope from mirrored to original rotations per unit mean target while walking. Use the other history’s estimate for each A21 retest. Never fit the residual on the retested path. Add the trim only to the body actuator command when walking, after A20 and before clipping and the existing 100 ms filter. No change to neuronal commands. The trim compensates the specific trained gait. It has no biological interpretation.

Require both positive slopes and |trim| ≤0.2. Replay both full minutes, preserving the A21 checks and thresholds for each, and require lower absolute net turns than untrimmed A21. Report absolute turns and orientation. Check odour command signs and ≥90% raw contrast on A10 and strong A22 with trim added even in nonwalking windows as a conservative actuator test. Also report actual walking-window output separately. A failure stays a failure. No production default.

## Results

A03-derived trims were +0.0803 and +0.0976. Both physical tests passed with A20. Net rotations were −1.55 and −1.07 and absolute heading changes 10.89 rotations each. Displacements were 92.8 and 278.0 mm versus 18.3 and 15.5 mm originally. Both full-interval sensory tests passed for both trims on each history (95.5–97.5% contrast retained). The walking-only results tell a different story. A22 had no active walking in the second strong epoch, and 622002 initially commanded left while walking during right-high. This is a body calibration result, not odour approach.

[Trajectories](phase2-a23-summary.csv) · [Sensory checks](phase2-a23-sensory.csv)
