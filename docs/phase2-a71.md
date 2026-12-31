# A71 · Does longer sensory evidence remove the missed pauses?

## Plan before analysis

A70 improved final pauses to 13/16 on A57. Two remaining misses were at the start of the final 500 ms and one followed noisy high contrast samples. Test one slower temporal pooling rule. On completed windows with combined activity ≥1, retain the last eight consecutive active windows of absolute normalized contrast. Reset on lower activity. With ≥5 samples suppress A56 walking when mean contrast <0.35. Once suppressed, release when the mean exceeds 0.45, two consecutive samples reach ≥0.4, or activity falls below 1. No forced walking, turn changes, sign, odour identity or schedule. Keep the underlying A56 state running.

Use exactly the A70 command criteria on A57 and the earlier A55 cross-check. Require ≥15/16 clean pauses and ≥15/16 timely sequences, no changes during silent receptor windows, ≤2% strong walking loss and no added entirely missed strong epochs. Publish all changes including losses. No threshold search. Further testing needs a separate protocol.

## Results

Passed the command screen. On A57 the gate yielded 16/16 clean pauses and 15/16 timely sequences. It suppressed 13 weak and five strong walking windows. The latter were in 657010 and 657011, leaving 1,054/1,059 strong samples. The same two strong epochs had no walking. A55 reached 16/16 on both measures, losing no strong samples. Neither panel changed any silent sample. The sensory gate can change the motor output downstream of the recorded brain. It has not demonstrated learned neural pausing.

[Changes](phase2-a71-changes.csv) · [Histories](phase2-a71-histories.csv) · [Analysis](../experiments/06_autonomy/pooled_pause.py)
