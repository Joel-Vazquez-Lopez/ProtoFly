# A103 · Where does steering stop translating into a turn?

## Plan and pass criteria before analysis

Reconstruct A81 memory on all 16 A57 development histories without changing any input. At 0.1 ms integrate the filtered turn and the ramped steering passed to gait.action_step. Count no new steering while the joints hold still under a stop command. Separate the first 50 ms of each restart from continuing walking and stops. Report signed steering in command × ms and thorax yaw in radians from 50 ms poses. Use requested direction only for scoring. Keep all 135 reversals.

Verify all walking flags, filter and applied endpoints within 1e−8 against A100, every restart trace against A81 if available, A102 walking sums and A100 yaw within 1e−8. Require exact partition of each turn within that tolerance. Stop interpretation on mismatch.

Test whether the side split persists with integrated steering. Require ≥8/12 left misses with positive sent steering and ≥5/8 right misses with nonpositive sent steering, each across ≥4 histories. Report zero walking separately. For each side flag a recurrent source if it covers ≥half its misses across ≥4 histories. Test ramp sign loss (positive filtered walking integral becomes nonpositive), stop loss (walking yaw positive but total nonpositive), restart loss (continuing yaw positive but walking yaw nonpositive), and opposed walking response (positive sent steering, nonpositive walking yaw). Categories may overlap. Also report first 100 ms versus remaining command and yaw, first 50 ms window with mean sent steering ≥0.1 toward cue, and turns never reaching it. Compare with successful turns. All are descriptive temporal associations. No causal inference, controller changes or fresh validation.
