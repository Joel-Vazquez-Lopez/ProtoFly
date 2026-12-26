# 49zl · Does sensory feedback bring the body to a rewarded source?

## Plan before simulation

Keep the 49zk mixed readout, memory and brain settings frozen. This first engineering screen uses the ten existing full and half strength 49zh/49zk seed pairs in numerical order. Do not count these as fresh evidence. Start one continuously simulated NeuroMechFly body at the origin facing forward after warm-up. Place a single source 22 mm away at +55° or −55° in that frame. Test DM1 and DM4, each rewarded and opposite, on each side.

Every 100 ms of motion recompute which antenna is closer from the actual thorax pose and whether the source is within 14 mm. Select that side's full-strength neural sample when near, half strength otherwise. Measurements are quantised. Use cached 900 ms brain responses for the same seed pair throughout a run, equivalent to resetting the brain and reusing its random draws at each sniff. The controller receives only neural predictions and walking windows. It gets no coordinates, true side, range, odour or reward labels. This closes the physical feedback loop with a static neural response table and compressed sampling time. It does not preserve continuous neural state.

Retain 49zi gains 0.8 and 0.2, 100 ms steering filter and walking hysteresis. Cycle through consecutive 50 ms windows from the selected sample. Keep the physics, gait, filter and walking state continuous for 2.4 s, checking contact every 50 ms. End at first entry within 5 mm. This is a geometric assay, with no feeding or stopping claim. Run a yoked open-loop control freezing the initial sensory sample under matched reward, and a blind control forcing low gain under matched reward. Cache only identical physical command sequences after verifying all feedback choices against the recorded poses.

Require matched contact in ≥8/10 per odour × side, mean closest approach at least 3 mm closer than opposite reward and than blind in each condition, and ≥9/10 seed averages closer than opposite. Require ≥0.8 upright throughout and ≥1 sensory-state change before contact in each matched hit. For feedback evidence require ≥2 mm mean advantage over frozen input per condition. Report every arm including failures. These engineering cutoffs and geometry are hand-set. If successful, test two separated sources with counterbalanced reward and side. If steering fails, inspect the paths and specify a revision before retesting. Use new neural draws for confirmation before claiming generalisation.

## Held-out bank plan before generation

Generate ten fresh paired banks with full seeds 490501–510 and half seeds 490601–610, using the unchanged simulator. Record both assignments and baseline for every stimulus. Keep the new outcomes sealed during development. Verify prefixes and apply the 49zh memory and mixed-decoder criteria separately per intensity when unsealed. Report any failures even if physical performance passes. Freeze the final assay and physical thresholds before evaluating on these banks.

## Development outcome and confirmation lock

Passed. In [160 development trials](49zl-dev.csv), all 40 matched approaches entered the patch and all 120 controls missed. Each hit included at least two sensory changes. Mean closest-distance gains over opposite reward were 5.79, 6.48, 14.01 and 13.99 mm for DM1 left, DM4 left, DM1 right and DM4 right. Corresponding frozen-input gains were 7.97, 8.03, 5.30 and 5.28 mm. Minimum upright score was 0.907. All ten seed means improved. The cache evaluated 428 distinct command prefixes. Repeat the identical experiment and thresholds on the reserved banks.
