# A51 · Regulate direct inhibition from bilateral sensory activity

## Plan before analysis or simulation

A50 showed that weakening the brake throughout disrupted pauses. Test one hand-set engineering rule driven by actual antennal receptor spikes in the recurrent model. Every 50 ms take the previous completed window's left and right spikes per receptor L and R. Set contrast to |L−R|/(L+R), zero if silent. Retain full inhibition when L+R < 1 spike per cell summed across sides. Otherwise scale only the four DNge054 to DNg100 weights by 1 − 0.98 × clip((contrast − 0.25)/0.25, 0, 1). The absolute difference gives no preferred direction. The floor protects against sparse spontaneous firing. The thresholds are chosen by hand to separate the existing strong and weak input regimes. This is an artificial sensory connection, not established anatomy. No cue labels, elapsed trial time, future spikes, motor commands or reward signal. Use no A49 depression.

Run all eight A39 seeds under both A39/A42 sequences from rest for seven seconds, unchanged A39 sensory adaptation, weights elsewhere, stimuli, walking and steering. At most two low-priority workers. Verify pulses, exact reference prefix before first weight change, and every applied weight against independently reconstructed bilateral events. Report all runs, mean retained weight in strong and weak epochs, pauses, latency, overshoot and simultaneous walking and direction.

Use all nine A49 gates unchanged. Require 16/16 timely restarts after confirmed stops, ≥6/8 sustained with both strong signs across both sequences, ≥3/4 strict per original order, ≥8/16 paired weak slots, ≥75% reference strong contrast, ≥6/8 forward restorations in each sequence (≥16 strong walking windows and ≥70% of pre-cue forward spikes), and ≥160/320 strong windows walking with correct direction. Require every gate. No tuning or default changes. Scheduled neural inputs cannot demonstrate physical approach or generalization to other concentrations.

## Results

**Six of nine gates passed. Keep the existing default.** Every run met the pre-cue walking requirement, held a 500 ms pause and restarted within 50–700 ms (median 250 ms). Fourteen reached 16/20 final walking windows. Six of eight histories sustained recovery with both strong directions correct in both orders.

| Strong-cue windows | Reference | A49 | A51 |
|---|---:|---:|---:|
| Walking | 22 | 102 | 267 |
| Correct direction | 253 | 256 | 267 |
| Both together | 15 | 75 | 222 |

Each column covers 320 windows, with 20 windows per run. These are repeated measurements from eight paired histories. Both strong signs were correct in all 16 runs. Total strong contrast reached 109.8% of reference. Paired weak direction reached 10/16. The absolute contrast rule reduced inhibition in 304/320 strong and 0/320 weak windows. Mean retained weight was 6.9% during strong cues and 100% during weak cues.

### Where A51 fell short

The binary walking command stayed on more often than forward spike counts recovered. Eleven runs reached 16/20 strong walking windows. Only two kept ≥70% of pre-cue forward spikes, and only reversed 639005 met both. Forward restoration was 0/8 original and 1/8 reversed, below six each. Across runs DNg100 produced 868 strong spikes against 1,458 in air. No overshoot exceeded 150%.

The strict original-order counts were 2/4 left-first and 4/4 right-first. Seed 639003 retained 59.8% of positive untreated contrast, below 75%. Seed 639007 walked in only 11/20 final windows. The order groups also differ in initial stimulation pairing.

This test used a hand-designed link from bilateral sensory activity to four inhibitory connections. It demonstrates a conditional neural command on the existing panel. The gate might respond to any large bilateral difference, regardless of absolute odour intensity. Physical approach, learning, anatomical support and performance on new concentrations remain untested. A next diagnostic could compare forward spike timing and gate persistence in the low-count walking windows. No follow-up was run.

[Individual runs](phase2-a51-summary.csv) · [Decision table](phase2-a51-gates.csv)

### Verification

Pulse and reference prefix checks passed. All 8,960 recorded weight values matched the independent reconstruction. The first verification compared the new table with the A49 CSV because a shared check retained the old path. After correcting that path all 14 checks passed across bilateral, depression, paired, cue and replication checks. Scores did not change. In the [recovery environment](recovery.md), run bilateral_gate.py for seeds 639001–639008 followed by bilateral_report.py and pytest on bilateral_checks.py.
