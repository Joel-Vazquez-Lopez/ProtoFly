# 49zr · Live Brian2 feedback without a response table

## Engineering pilot plan before runs

Can the body reach a single rewarded patch with a persistent spiking brain? Use 49zl geometry, 2.4 s movement limit, 5 mm contact and the same physics. Use the first two 49zq far seeds 490801–2 in order for exact initial replay checks. This is a timing and integration pilot on known seeds, not a further validation cohort. Test each odour on both sides under matched and opposite assignments and frozen initial sensory rates under matched reward. Run all 24 trials. Verify the 200 ms KC prefix and 900 ms counts against saved neural observations. Never supply the saved arrays to the controller.

Start with the same one-second neural sample at rest. Latch its 49zk mixed reward prediction for the encounter, giving gain 0.8 or 0.2. Maintain the synaptic update from 300 ms onward. Use the initial decoded side for the first 100 ms of motion. At every subsequent 100 ms boundary set the actual Poisson rates from current position and heading, or hold the initial rates for the frozen arm. Advance the same Brian2 network by 100 ms with no restore, reseed or time compression. Compute steering side from the higher mean firing of left versus right identity-channel receptor cells during that window, retaining the previous direction on exact ties. This hand-set sensory readout avoids applying a 900 ms decoder to a short window. Use DNg100 counts from the latest two 50 ms windows for the walking gate. The brain and body advance in alternating blocks with a one-block sensorimotor delay. Both retain state.

Require exact initial replay for every condition. Require ≥7/8 matched contacts, ≥1/2 per odour × side, ≤2/8 contacts for opposite and for frozen, and ≥3 mm mean closest-distance advantage over each control overall. Require upright ≥0.8 throughout and actual sensory-rate changes before every live matched contact. Report per trial and any limitations. No adjustment of the match score, movement gains or geometry.

## Diagnostic plan before trace comparison

One left DM4 pair on 490802 reached under opposite reward and timed out under matched reward. Compare every pilot trial's initial reward and side predictions to the expected assignment and starting side. Check agreement against the 49zq export and count wrong-side indications from the receptor readout after movement begins, excluding ties. If the initial gain is reversed and subsequent receptor signs agree with the simulated sensory rates, classify the pair as consistent with a latched prediction error. This descriptive comparison does not isolate a causal effect.

## Results · 27 December 2026

**Pilot passed at the minimum matched contact count.** All 24 initial replays matched the saved 49zq prefix, counts and final walking windows. [Matched contacts](49zr-results.csv) were 7/8 at 1.25–1.50 s of motion, opposite 1/8 and frozen 0/8. Mean minimum distances were 5.26, 13.91 and 10.95 mm respectively. Minimum upright score was 0.902. Every matched hit followed at least two changes in actual sensory rates.

[All 472 later receptor comparisons](49zr-traces.csv) agreed with the applied direction, with no ties. Initial scores matched the export. There was one initial side error and three match errors, including the duplicate frozen condition. For seed 490802 left DM4, matched scored −0.514 and opposite +0.129. The gain stayed reversed throughout both runs. The result is consistent with the decision being wrong from the start. The steering side after the first block comes from a hand-set receptor comparison. The match gain is fixed for the encounter. An initial one-second sample is followed by 100 ms neural updates between successive motion blocks, with no new update after contact or the final block.

Run each block in the body environment with Brian2 available after 49zq. Replays require the neural files, not just exported controller scores.

```sh
D=experiments/05_learning
for block in 0 1; do
  PYTHONPATH=src .venv-body/bin/python "$D/49zr_live.py" --block "$block"
done
.venv/bin/python "$D/49zr_report.py"
```
