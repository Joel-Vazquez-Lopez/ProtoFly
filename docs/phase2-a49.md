# A49 · Can activity-dependent inhibition preserve movement and stopping?

## Plan before running

Test one engineering hypothesis in the full recurrent brain. A48 implicated direct DNge054 inhibition of DNg100. Replace only those four connections with depressing synapses of identical initial strength and delay. Start fully available, deliver the available fraction on each arrival, then consume 60% of what remains. Recover exponentially toward full availability with an 80 ms time constant. This should preserve an isolated brake and attenuate sustained firing. These are hand-set values, with no claim of measured physiology. No stimulus, timing, gait or reward information is available to this rule.

Run the 16 matched seven-second A39/A42 adapted sequences, two low-priority workers maximum. Keep all other weights, sensory adaptation, inputs and walking thresholds fixed. Check four inhibitory connections, original strengths, exact pulses, no stimulation after 4 s, and independently reconstruct depression from presynaptic ticks. Compare to the intact A48 reference. Report every run and any failure.

Require all six A47 criteria unchanged (16/16 timely restarts after confirmed stops, ≥6/8 sustained with both strong signs across both sequences, ≥3/4 strict per original order, ≥8/16 paired weak slots, ≥75% reference strong contrast). Also require A48 forward restoration (≥16 strong walking windows and ≥70% of pre-odour spikes in ≥6/8 per sequence) and ≥160/320 strong windows with concurrent walking and correct raw direction. Report walking through the stop window separately from delayed restart, plus any overshoot above 150% of pre-cue forward spikes. All gates required. No retuning, default change or physical navigation claim.

## Results

**Reject the candidate. Two of nine gates passed.** The 16 recurrent runs used the same eight histories in two orders. The mean fraction of direct inhibitory weight delivered during the strong cue was 23.4% of full strength for the same presynaptic arrivals. All four connection identities, initial weights, per-run delivery sums and final event states checked against an independent reconstruction.

| Strong-cue windows | A48 intact | A49 |
|---|---:|---:|
| Walking | 22/320 | 102/320 |
| Correct raw direction | 253/320 | 256/320 |
| Walking and correct direction | 15/320 | 75/320 |

The joint target was 160. Only one run reached 16 strong walking windows. None reached 70% of its own pre-cue forward spike count, so neither order had a forward restoration pass. Total forward counts were 426 during strong odour and 1,356 in air. No run exceeded 150%. Both strong signs were correct in 15/16 runs. Total contrast reached 102.9% of reference and paired weak accuracy reached 8/16. These were the only two passing gates.

Five runs held the required 500 ms stop. All five restarted within 350 ms. Of the other eleven, nine walked in part of the stop window and two walked throughout. Those eleven cannot count as timely restarts. Eleven of 16 met the final walking threshold regardless of earlier stopping. Strict passes reached 1/4 per original order, and 0/8 histories passed sustained recovery with both strong signs across both sequences.

Repeated inhibition weakened enough to disrupt the later pause while strong-cue forward output remained low. A48's fixed-input omission and A49's partial, recurrent change are different interventions. Their gap cannot by itself isolate the contribution of network feedback. A useful next diagnostic would compare the same depression rule in fixed-input replay with the recorded recurrent runs. No such follow-up or controller change was made. These are neural commands under scheduled cues, with no physical approach measurement.

In the [recovery environment](recovery.md), run depression.py once per seed 639001–639008, then depression_report.py. All 11 checks in depression_checks.py, cue_checks.py and replication_checks.py passed.

[Individual runs](phase2-a49-summary.csv) · [Decision table](phase2-a49-gates.csv)
