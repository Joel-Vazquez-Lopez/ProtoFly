# 49zx · Can live synaptic readout tolerate a missing reward?

## Plan before simulation

Keep the 49zv live task, two initial observations, simultaneous stimulation during movement, gait, receptor steering, contact-triggered taste and MN9 threshold. Add one passive Brian2 accumulator with one plastic input per annotated olfactory ORN, no feedback into the connectome. Tie initial weights by receptor type and initialise to zero. During each final 900 ms sample each receptor spike adds its synaptic weight to the accumulator. Reset the accumulator at the start of each counting window. Choose using the two actual accumulator states. Verify numerical equality to independently counted type spikes dotted with weights. Apply the 49zw signed contrast update only on contact, with carryover 0.6. Persist only the added synaptic weights across episode resets. No assignment-specific policy or prior decoder. These added connections, reset, weight tying, eligibility calculation, threshold and update are engineered.

Two 12-episode sequences share seeds 492001–12, alternating layout and changing presentation order every two trials. Start sugar on opposite odours. Suppress sugar on episode 5 in both sequences, then restore it. Move sugar to the other odour from episode 8 in sequence 0 and episode 9 in sequence 1. Do not expose the schedule to the learner. Report every contact and MN9 count. Require exact agreement of sensory samples across sequences, readout agreement within 1e-7 absolute error, ≥22/24 taste classifications correct including timeouts as errors, ≥5/6 rewarded contacts on episodes 2–4, both sequences reaching the intended patch on 5 and 6, both reaching the new reward by switch + 2, ≥4/5 correct contacts from switch + 2 through episode 12 and upright ≥0.8. Report the immediate reversal cost. Audit one-step zero-carryover choices using the actual preceding contact, and no-update choices on the same initial observations. Require both zero-carryover decisions to be wrong on episode 6. These are decision controls only. Do not retune on this pilot.

## Results · 27 December 2026

**Both sequences returned after the omission and both later reversed.** The 2,247 added synapses delivered scores within 2.1 × 10⁻¹⁰ of the independent count calculation. Both sequences saw the same paired observations. All 24 trials reached a patch. The taste rule classified 23/24 contacts correctly. Episodes 2–4 had 6/6 intended contacts. Both flies chose the intended odour on the omission and on return (4/4). Zero carryover would have made both episode 6 choices incorrectly.

![Contact and live MN9 measurements across two sequences](49zx-taste.png)

The first sequence moved sugar at episode 8. The fly returned to the old odour twice before switching at episode 10. The second moved sugar at episode 9 and the fly switched at episode 10. In that second sequence a real sugar contact on episode 6 gave only 18 spikes, below 30. After that false negative, the fly briefly chose the wrong odour on episode 7 and corrected on episode 8. A single missing reward was tolerated, but two consecutive low signals could still cause an unwanted switch.

The late reversal window yielded 5/5 rewarded contacts. The one-step zero-carryover comparison gave 5/5 correct choices in that window, and no updates gave 2/5. These comparisons do not simulate alternative physical paths. Minimum upright score was 0.909. This pilot involved two schedules sharing 12 initial samples, not independent animals. The added integrator reads pooled receptor spikes directly and is outside the native mushroom-body circuit.

See [episode results](49zx-results.csv), [paired input counts](49zx-samples.csv) and [motion traces](49zx-traces.csv). The numbered columns follow the 49zv conventions. Sugar is the intended identity, delivered is actual sugar contact and correct indicates contact with the intended odour even on episode 5.

## Reproduction

Use the local inputs for 49zv. Run from the repository root.

```sh
D=experiments/05_learning
for block in 0 1; do
  PYTHONPATH=src .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --synaptic
done
.venv/bin/python "$D/49zx_report.py"
.venv/bin/python "$D/49zx_plot.py"
```
