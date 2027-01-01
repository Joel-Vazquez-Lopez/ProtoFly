# Walking after odour withdrawal

**Two fresh simulated brains restarted walking commands within 250 ms of the last cue ending.** Neither untreated control restarted. The corresponding body replays moved again, but neither history passed every test. One missed a walking-duration threshold and the other turned the wrong way for a strong right cue.

![Matched physical restart trajectories](phase2-restart.png)

The experiment used a 500 ms walking stimulus at startup, strong and weak odour pulses in opposite orders, then three seconds of air. The candidate adds continuous spike-frequency adaptation to the model’s 3,395 olfactory, antennal lobe projection and local neurons. Each spike adds 0.25 mV to a subtractive drive that decays with a one-second time constant. These are experimental parameters. No connections were removed, no state was reset at odour offset and no stored spike train or new drive initiated the restart. The default model is unchanged.

## Eight additional paired histories

[The A39 replication](phase2-a39.md) found that **all eight adapted histories restarted within 750 ms** after confirmed stopping. None of the eight untreated controls restarted. All strong left and right cues had the correct sign in the adapted histories. Six histories met the joint criteria. This missed the prespecified requirement of three or more successes in each order, with two left-first and four right-first.

![Walking and strong odour steering on all eight paired histories](phase2-replication.png)

[The A40 timing analysis](phase2-a40.md) found two separate failures. One walking bout fell one window short of the persistence threshold. In a different history a left cue elicited a correct initial response but the sign reversed within the cue. Only 11 of 160 strong-cue windows had an active walking command. These are neural measurements. The physical runs above used different histories.

## Why walking stopped

![Unmodified sensory and motor time courses](phase2-recovery.png)

- [A32](phase2-a32.md) measured persistent DNge054 firing despite sensory silence. DNbe003 retained excitation but received much stronger inhibition.
- [A33](phase2-a33.md) found that removing AL-AST1 and PLP096 arrivals together in fixed replay reduced late DNge054 firing by about 63%. Removing DNge054 and CB0543 arrivals restored DNbe003 output. These are isolated diagnostics.
- [A34](phase2-a34.md) tested adaptation directly on the inhibitory cells. Brief recovery did not last.
- [A35](phase2-a35.md) traced PLP096 activity to M_l2PNm16 and much of CB0543 activity to DNbe007. AL-AST1 had more distributed inputs.
- [A36](phase2-a36.md) moved adaptation upstream. The lower gain passed both development histories and was frozen.
- [A37](phase2-a37.md) tested that setting on independent histories against paired controls. Both restarted, but one produced 15 of 20 required final walking windows against a threshold of 16. The other missed the strong right steering sign. Each also missed a weak cue.
- [A38](phase2-a38.md) replayed those spikes through the trained body with the [existing optional calibration](balance.md). Final-second displacement was 14.11 and 19.25 mm with adaptation, versus 0.04 and 0.08 mm without it.

The trajectories use pre-recorded commands and do not provide feedback to the brain. These tests address recovery after a stop. They do not establish spontaneous starts from rest, navigation to a source, biological fidelity or reliable performance across populations.

## Reproduce

From the repository root with the [autonomy setup](autonomy.md), the first command verifies the saved evidence with NumPy, pandas and pytest. Regeneration needs the local model data, annotation table, A25 records and body assets and will rewrite experiment outputs.

```sh
export PYTHONPATH=src OPENBLAS_NUM_THREADS=1
p=experiments/06_autonomy
py=.venv/bin/python
"$py" -m pytest -q "$p/recovery_checks.py"
for seed in 625001 625002; do "$py" "$p/recovery.py" "$seed"; done
"$py" "$p/recovery_report.py"
"$py" "$p/adapt_screen.py" --collect
for seed in 625001 625002; do "$py" "$p/recovery.py" "$seed" --adapt; done
"$py" "$p/above.py" --collect
for seed in 625001 625002; do "$py" "$p/recovery.py" "$seed" --olf; done
"$py" "$p/adapt_report.py" --olf
for seed in 637001 637002; do "$py" "$p/recovery.py" "$seed" --fresh; done
"$py" "$p/restart.py" neural
for seed in 637001 637002; do .venv-body/bin/python "$p/restart.py" "$seed"; done
"$py" "$p/restart.py" body
MPLBACKEND=Agg "$py" "$p/recovery_figure.py"
MPLBACKEND=Agg "$py" "$p/restart_figure.py"
```

Spike ticks are 0.1 ms. The first restart bin counts 50 ms windows from offset, with −1 for no restart. Body archive columns match A03. Candidate output is scored independently of the unmodified references.

## Replication and diagnostic controls

The A39 reference uses 0.25 mV adaptation in 3,395 sensory cells. [A41](phase2-a41.md) restricted adaptation to the 1,114 central ALPN and ALLN cells. Recorded events were identical to the A39 adapted histories. [A42](phase2-a42.md) held the initial history fixed and swapped the high side throughout each cue sequence. All eight restarted again, but only five histories met both timing and strong-direction requirements under both sequences. [A43](phase2-a43.md) separated common steering bias from loss of directional ordering. Of 16 paired weak-cue comparisons, six produced both correct signs, seven had a directional difference masked by an offset and three reversed the expected ordering.

These are reused histories, not extra independent samples. Control and adapted trajectories share input pulses. The weak-odour comparisons are exploratory. Each trial follows its own preceding cue sequence.

### Regenerate A39–A44

Use the repository root and the same environments and upstream records described above. The A39 runner skips seeds with both files present. The signal trace checks the previous histories before writing its own smaller archives. The recorded analyses can also run without new simulations using the last test command.

```sh
export PYTHONPATH=src OPENBLAS_NUM_THREADS=1
p=experiments/06_autonomy
py=.venv/bin/python
for seed in 639001 639002 639003 639004 639005 639006 639007 639008; do
  "$py" "$p/replication.py" "$seed"
  "$py" "$p/central.py" "$seed"
  "$py" "$p/crossover.py" "$seed"
done
"$py" "$p/replication.py" score
"$py" "$p/diagnose.py"
MPLBACKEND=Agg "$py" "$p/replication_figure.py"
"$py" "$p/central_report.py"
"$py" "$p/crossover_report.py"
"$py" "$p/paired_signal.py"
for order in a39 a42; do "$py" "$p/signal_trace.py" "$order"; done
"$py" "$p/signal_report.py"
"$py" -m pytest -q "$p/replication_checks.py"
```

[A44](phase2-a44.md) repeated the three reversed comparisons with additional recordings. Left-high versus right-high ordering remained positive in the antennal and projection neuron populations. In two cases the six steering sources already showed reversed ordering. In the third case the ordering changed sign when the motor command was clipped. No individual omission restored both signs on these paired trials. This locates several failure points without showing a unique cause.

[A45](phase2-a45.md) added mild adaptation to the twelve steering sources. All 16 sequences restarted, but only five of sixteen paired weak comparisons were correct. The candidate failed. A39 remains the reference. For A45 run local_adapt.py once for each A39 seed, followed by local_report.py under the same environment.

[A46](phase2-a46.md) separated the two central populations. Projection adaptation alone often gave early restarts but never sustained the required final walking. Local adaptation alone gave better weak direction but only one timely restart. Neither passes. [A47](phase2-a47.md) tests the two together at different gains.

[A47 results](phase2-a47.md) reached 3/4 strict passes in each original order and preserved both strong steering signs on every run. One restart was late and paired weak direction stayed at 6/16. The candidate failed. Only 27/320 strong-cue windows showed walking. The next diagnostic is to trace the loss of walking during the strong cue. No default changes.

[A48](phase2-a48.md) traced suppression to the forward neurons before the walking gate. Omitting direct DNge054 inhibition of DNg100 in fixed-input replay restored forward activity in 13/16 sequences. The indirect route alone restored 0/16. Steering was held fixed. Natural stopping and navigation with changed inhibition remain untested.

[A49](phase2-a49.md) tested short-term depression of the four direct inhibitory connections in the recurrent brain. Correct steering while walking rose from 15 to 75 of 320 strong windows. Only five runs held the full pause, and no run met the forward restoration criterion. Reject this setting and retain the reference.

[A50](phase2-a50.md) attributed 78% of the strong walking deficit between A48 direct omission and A49 to remaining direct inhibition and 22% to changed external inputs in the specified replay order. Limiting depression to the strong cue preserved later stopping, but used known cue timing and still missed the forward target. No default changes.

[A51](phase2-a51.md) used the previous 50 ms of bilateral receptor activity to regulate the four connections. All 16 runs stopped and restarted on time. Walking with correct direction reached 222/320 strong windows. Only one run restored both walking duration and forward spike count. The hand-set rule failed three gates and remains experimental.

[A52](phase2-a52.md) replayed A51 through the trained body. Keeping walking active below the start threshold added a median 6.98 mm of strong-cue forward progress versus the memoryless control. The original gate passed all physical criteria in 11/16 runs. Four right turns missed. Sensory input was independent of body motion.

[A53](phase2-a53.md) traced three right-turn misses to leftward filter state carried into the cue. A diagnostic reset rescued three while preserving all 12 previously correct right turns. The fourth had a leftward raw steering command during walking. Neutral steering produced rightward drift in all four. No controller change.

[A54](phase2-a54.md) used bilateral receptor spikes to clear stale steering without a cue clock. The sensory rule passed all 11 panel criteria, including 16/16 correct reversals and 14/16 complete body passes. The motor-only alternative failed four criteria. The rule remains experimental pending independent histories with varying cue timing.

[A55](phase2-a55.md) tested A54 on 16 independent histories with 40 irregular reversals. The sensory rule detected every strong transition and improved correct body reversals from 30 to 35. Only 9/16 histories passed all physical checks against a target of 12. Two missed turns had no walking command throughout the cue.

[A56](phase2-a56.md) allowed sustained forward activity to start walking. Complete physical passes rose from 9 to 13 of 16 on the A55 histories. Both zero-walking misses responded to forced walking in isolated diagnostic replays. The candidate still recorded one small correct turn with walking off. Independent validation remains open.

[A57](phase2-a57.md) failed independent validation on longer, noisy histories. The sustained-drive rule increased median speed but produced 104/135 correct reversals versus 110/135 with the earlier walking rule. No A56 history passed every criterion. One body overturned. No default changes.

[A58](phase2-a58.md) reproduced the overturn following a 100 ms walking burst during a turn. Omitting either half prevented the fall. Late errors also increased in stable histories, with poor overlap of walking and directional commands and misses despite correctly signed steering. Replaying individual turns from fresh posture halved the full-panel error gap but failed that criterion on stable histories.

[A59](phase2-a59.md) tested blending steering during overlapping stance and adding a 10 ms gait-speed ramp. Blend improved late turns from 32 to 37 of 48, but both candidates overturned earlier in 657014. Ramp introduced another fall. Neither passed.

[A60](phase2-a60.md) recorded per-leg contact during the falls. Scaling joint excursions from contact and thorax motion kept 16/16 histories upright, as did a matched fixed reduction. Both had 111/135 correct reversals. The tests did not establish that feedback timing was beneficial. Neither candidate passed the combined criteria.

[A61](phase2-a61.md) traced contact positions, reaction forces and moments. No warning marker recurred across two falls. Individual leg feedback kept 657014 upright but overturned 657001. Both arms kept 15/16 upright, with 107/135 correct reversals locally and 111/135 under matched uniform scaling.

[A62](phase2-a62.md) measured 65.4% tipping and 70.5% recovery persistence over 5 ms. The median landing shift was 0.00583 mm. Both swing rules kept 15/16 upright with 110/135 correct reversals. In 657014 recovery gave way to renewed tipping at scheduled stance onset.

[A63](phase2-a63.md) measured first ground returns from 5 to 58 ms across leg medians. Prediction error fell by 49.7%, but 71.7% of matched forecast landings occurred at or after scheduled stance. Both interventions kept 15/16 upright. Forecast scored 104/135 reversals versus 112/135 with present lean.

[A64](phase2-a64.md) held corrections through all 1,710 confirmed supports. Median matched foot shift reached 0.0728 mm, but two targeted legs remained airborne during the original fall. Load control kept 15/16 upright and achieved 102/135 reversals versus 112/135 for the original.

[A65](phase2-a65.md) measured 0.852 and 1.240 mm of clearance at the corrective decision in 657014. Selective extension triggered only twice before loss. Broad extension raised matched support by 11.1 percentage points but cost six correct reversals. All three conditions kept 15/16 upright.

[A66](phase2-a66.md) measured 0.364 mm of thorax rise and 0.840 mm of right front leg motion relative to the thorax in the first 30 ms. Half lift caused an additional fall. Smoother re-entry delayed the first balance loss in 657014 from 1614 to 2611 ms but reduced correct reversals to 107/135.

## Restart stability and steering

[The A67–A84 report](phase2-a67-a84.md) covers restart mechanics, pauses, independent validation and subsequent steering tests. [A72](phase2-a72.md) passed ten mechanical criteria on development recordings. [A77](phase2-a77.md) reproduced the rescue with identical motion up to the affected restart. [A75](phase2-a75.md) then showed 16/16 clean upright pauses on new histories, up from 12/16. Both conditions reached 105/133 reversals, including 49/65 right, with no full passes. [A79](phase2-a79.md) found drift to the right during straight walking and strong dependence on gait phase. [A80](phase2-a80.md) failed to improve steering with recent rotation feedback. The experimental rules remain separate from the defaults.

[A81](phase2-a81.md) kept a compatible motor burst for up to 150 ms. On development recordings this yielded 115/135 reversals and four full passes. [A82](phase2-a82.md) found six more sustained turns with uncertainty spanning zero. [A83](phase2-a83.md) increased walking but lost seven correct reversals, all on the right in aggregate. [A84](phase2-a84.md) associated later sign losses with altered gait phase. A causal comparison remains open.

[The A85–A90 matched-state experiments](phase2-a85-a90.md) recovered four of six lost turns by smoothly switching gait schedule, but switching the other way recreated none. Only one of nine changed turns consistently followed the schedule. In 16 continuous development recordings both sensory-triggered variants stayed upright but each scored 111/135, below A81 at 115/135. The motor-memory controller remains the experimental reference.

[A91](phase2-a91.md) forked the body at 101 sensory requests. Returning to the original schedule changed only four of 168 later turn directions, compared with 31 for a persistent shift. Neither intervention improved steering. [A92](phase2-a92.md) found that one balance dip lasted 2–3 ms. Differences in velocity and foot contact were larger in pooled comparisons but missed the recording-level consistency threshold.

[A93](phase2-a93.md) exchanged horizontal velocity between matched histories in both directions. None of 60 large steering gaps closed by half in both directions. All 336 swaps stayed upright through the tested turn. [A94](phase2-a94.md) found that walking starts also received much larger perturbations. Neither test justified changing the controller.

[A95](phase2-a95.md) matched the donor's turning rate while keeping thorax translation fixed. None of 60 large differences closed reciprocally and no wrong turn became correct. [A96](phase2-a96.md) found one candidate among 24 leg measures. [A97](phase2-a97.md) found limited overlap after matching walking state and other-leg posture. Right-front joint configuration remains an exploratory lead.

[A98](phase2-a98.md) tested mirrored front-leg stride adjustments on all 135 reversals. None of the four variants improved on the original 115 correct. [A99](phase2-a99.md) found a 0.00175 rad median steering difference favouring the initially airborne leg on turns with one grounded front foot. Both contact-state hypotheses missed their criteria. No controller change.

[A100](phase2-a100.md) verified six-leg impulses against changes in angular momentum. No single leg passed the opposition criterion. [A101](phase2-a101.md) found shorter walking exposure in all 12 informative histories. [A102](phase2-a102.md) found useful steering during stops in 14 of 20 misses. Even crediting only favourable upstream stopped commands flipped just four command sums, all right. No controller change.

[A103](phase2-a103.md) found eight left misses despite positive steering and nonpositive walking yaw. [A104](phase2-a104.md) removed steering abruptly. [A105](phase2-a105.md) removed it smoothly and confirmed a rightward tendency across all 16 histories. Steering helped all eight selected left misses. The right-side interference result failed the smooth check.

[A106](phase2-a106.md) compared neutral and inherited starts. Previous steering including the fade added a median 0.180 rad right across 129 paired turns. Both uninterrupted controls turned right during startup but fell below the sustained drift threshold. No controller change.

[A107](phase2-a107.md) crossed starting history with the last 50 ms of steering. The state effect passed both comparisons, with positive medians in 15/16 histories. The fade effect dropped from 3.60° to 0.13° when the switch was smoothed. No controller change.

[A108](phase2-a108.md) exchanged all body and joint velocities between matched gait phases. Retained configuration dominated at reversal and after 50 ms of walking. All 516 swaps passed the impact checks. Physical posture and retained controller state remain bundled.

[A109](phase2-a109.md) tested held targets and ongoing balance adjustments from identical physical checkpoints. Native targets matched at all 79 pauses. With both changes applied, 10.80° of median excess rotation remained. All four conditions stayed upright. No controller change.

[A110](phase2-a110.md) measured joint configuration, foot placement and ground forces on 129 matched turns. Three of 48 features passed, one on each leg pair. Front-leg rightward torque was the clearest mechanical lead. No linked cause was established.

[A111](phase2-a111.md) tested wider, narrower and mirrored lateral front-foot adjustments. All preserved balance. None reduced drift reliably. Left-front contact came after the pulse ended in every complete window, including unchanged walking.

[A112](phase2-a112.md) used the same contact-triggered release rule on both feet. All delivery and stability checks passed. Narrowing gave the largest median drift reduction (0.26°), below target. No default change.

[A113](phase2-a113.md) split front-leg torque across 129 paired turns. Sideways force during shared stance dominated contact location and tracked yaw (ρ = 0.443). Unmatched stance opposed the excess. No controller change.

[A114](phase2-a114.md) tested independent front-leg load feedback. Yielding reduced median drift by 0.45° (97.5% interval −0.20° to +1.03°). Both responses passed safety and steering tolerances. Neither passed load or drift criteria. No default change.

[A115](phase2-a115.md) compared shared and independent 50 ms load memory. Median drift reductions were −0.003° and +0.376°. Both intervals included zero. Both controllers passed balance and steering tolerances but missed the load and drift targets. No default change.
