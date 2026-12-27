# 49zv · Learn from live taste and reverse within the same memory

## Plan before live taste trials

Run two eight-episode sequences with opposite initial sugar locations. Move sugar to the other odour after episode four without notifying the controller. Use paired fresh seeds 491001–8, alternating layout each episode and presentation order every two. Keep the 49zs physics and uninterrupted neural activity within each episode. Reset body and spiking state between episodes. Only the signed sensory trace from 49zt–u persists. Begin empty. Supply no assigned reward template, match classifier, precomputed taste, or assignment-specific neural activity. Use the same two initial observations, summing actual last-900-ms receptor counts by type. Choose by signed cosine and use high-gain receptor steering during simultaneous stimulation. On a receptor tie initially favour left, then hold the prior direction.

After first contact freeze position for a one-second taste assay, maintaining the two odour drives at contact pose. The environment alone sets the experiment 45 sugar inputs to 100 Hz on sugar contact and zero otherwise. Use actual bilateral MN9 spikes from the last 900 ms of that same network to update the selected trace at the frozen cutoff of 30. No update after timeout. This is a contact-triggered memory model with a hand-set negative omission rule, not biological synaptic learning. The only post-contact information passed into the learner is MN9 count.

Require paired initial decisions to agree, ≥14/16 correct taste classifications counting timeouts against, ≥5/6 rewarded contacts on episodes 2–4 pooled, ≥5/6 on episodes 6–8, both sequences reaching the new reward by episode 7, and minimum upright ≥0.8. Report every trial, especially the first post-switch encounter, counts and failures. Compare with offline decisions on the exact same initial observations with updating disabled and with memory frozen after episode four. These counterfactual choices do not establish physical arrival. Require ≥25 percentage point late reversal decision advantage over each control. If taste fails do not tune the threshold on the evaluation data.

## Implementation and reproduction

Experiment 45's reference list has 20 sugar neurons present in this graph. The same 20 are driven here. Only the environment knows the current sugar patch. It tests contact against the final thorax position and supplies 100 Hz sugar input or zero after contact. Two MN9 cells supply the observed count. The actuator receives the chosen receptor channel, bilateral activity and walking counts. The signed memory receives only the vector from the pursued sample and measured MN9 count.

The sequences share seeds and layout so the initial receptor observations should agree exactly. The report asserts that equality, reconstructs the scores and no-update and frozen decisions, and independently checks the pose-dependent stimulus bins, controller transitions, earliest patch crossing, trial clocks and upright score. Frozen choices use a trace updated only through episode four. No counterfactual physical motion is simulated. The episode reset discards fast neural state. The signed trace is external to the spiking network. A fixed pairing of episode with layout, order and random seed limits generalisation.

Use the same local connectome and gait files as 49zs. The 49zv taste simulation does not require the assignment-specific 49z controller, 49zk coefficients or cached MN9 responses. If needed, the 42c gait can be restored using [49zq](49zq-replication.md#reproduction).

```sh
D=experiments/05_learning
for block in 0 1; do
  PYTHONPATH=src .venv-body/bin/python "$D/49zv_taste.py" --block "$block"
done
.venv/bin/python "$D/49zv_report.py"
.venv/bin/python "$D/49zv_plot.py"
```

In the tables 0 denotes DM1 and 1 DM4 for the initial sugar condition, first sample, sugar location, choice and contact. Layout gives the side of DM1, with 0 for left and 1 for right. Contact −1 means timeout. The two score columns follow presentation order. Times in the trajectory files count body movement in milliseconds. Each episode also includes two seconds of initial sampling and one second of taste measurement on contact.

## Result · 27 December 2026

**Both paired sequences passed the pilot criteria.** The fly reached the selected patch in every episode. Both first decisions selected DM1, giving one rewarded and one unrewarded initial contact. Episodes 2–4 produced 6/6 rewarded contacts. Both sequences returned to the old odour on episode 5 and encountered empty patches. Their measured MN9 counts dropped to 13 and 9. Both selected the newly rewarded odour on episode 6 and maintained that preference through episode 8. This gave 6/6 rewarded reversal contacts, against 3/6 correct counterfactual choices with no updates and 0/6 with a frozen trace.

![Two live taste sequences with sugar reassigned after episode four](49zv-taste.png)

Across all 16 episodes there were 13 rewarded contacts, three empty contacts and no timeouts. Sugar gave 44–153 spikes and empty contacts gave 9–13. The prespecified 30-spike cutoff separated all 16 outcomes. Minimum upright score was 0.909. The [paired sensory observations](49zv-samples.csv) were exactly equal across assignments before each walk. Columns are 53 receptor types in sorted annotation order. The [episode table](49zv-results.csv) and [50 ms trajectories](49zv-traces.csv) retain all choices, contacts and errors. The test in 49zt_checks.py reconstructs decisions from the public vectors and prior MN9 counts.

This is evidence that a simulated fly using a hand-built memory can change its behaviour after its own taste experience. The two paired schedules share eight seeds. The controller assumes a binary environment and treats an empty contact as a reason to switch. A one-outcome strategy can solve this task, so success does not establish a biological learning mechanism, long-term retention or robustness to occasional omitted rewards.
