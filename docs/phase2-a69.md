# A69 · Pause failures and steering discontinuities

## Plan before analysis

Use the A66 original and A57 recordings. For each final 500 ms pause window, decompose planar path length into commanded walking and held pose using the same 50 ms intervals and 10% of pre-odour path threshold as A59. Retain the inverted history separately. Attribute a failed upright pause to commanded walking if walking intervals contribute >50% of drift, otherwise to passive motion. Call a recurring contributor only if present in at least two upright failures. Record raw DNg100 counts, left and right sensed rates and rolling walking state throughout the last second of weak input and first second after offset. Use labels for scoring only.

For each A67 restart before first loss compare filtered turn after any sensory reset at restart with the last applied turn at the stop. Flag a discontinuity if the magnitude of the difference exceeds 0.40 on the normalized turn scale. Require the flag at 657014/1550 and ≤20% of other complete stable windows to call it selective. Report absolute steering, stop duration, active tripod and initial tilt. These two analyses are descriptive on a development panel. No model changes.

## Results

All three upright failures were dominated by movement during walking commands. Walking and held distances were 1.772 and 0.033 mm in 657003, 2.236 and 0.045 in 657008, and 1.493 and 0.020 in 657009. One to three active windows sufficed. Inverted 657014 had almost no drift despite two walking commands. The steering change was 0.653 at the index restart, from −0.203 to −0.856 after a 250 ms stop. It also exceeded 0.40 on 50/169 stable restarts (29.6%), so it failed the specificity gate. This is a risk hypothesis only.

[Pause drift](phase2-a69-pauses.csv) · [Signals](phase2-a69-signals.csv) · [Steering](phase2-a69-jumps.csv) · [Analysis](../experiments/06_autonomy/pause_source.py)
