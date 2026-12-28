# Roadmap and status

Last updated 28 December 2026.

| # | Step | Status |
|---|---|---|
| 1 | Reconstruct a connectome-constrained digital *Drosophila* | Done (Phase 0). FlyWire-based whole-brain LIF model. |
| 2 | Validate neural and sensory dynamics | Mostly done; limits documented in [biological_fidelity.md](biological_fidelity.md) and [dynamics_fidelity.md](dynamics_fidelity.md). In this model any odour recruits DNge054 and silences the walking command DNg100; a diagnostic lesion is used to work around it ([phase0_closeout.md](phase0_closeout.md)). |
| - | Body (NeuroMechFly, flygym 2.1.1) | Working ([embodiment.md](embodiment.md)): own trained gait; with the lesion the brain steers the body towards odour; 8 of 10 runs reach food, with increased MN9 activity on the patch. |
| 3 | Biologically plausible learning | **Open.** A calibrated spike reader passed two cohorts and adapted to a second reversal. Native reward acquisition and action selection remain unresolved ([learning.md](learning.md), 47–49zzfm). |
| 4 | Validate learning in a single digital fly | Not started (needs 3). |
| 5-9 | Five learning flies, information transfer, shared signalling, language-like properties, mechanisms | Not started. |

## Where step 3 stands

- The plain mushroom-body rule (dopamine-paired depression of the KC to MBON synapses of the Kenyon cells active
  during reward) lowers the response to the trained and the untrained odour alike (experiments 49, 49d, 49e).
- At the model's own synaptic strengths the MBONs hardly depend on Kenyon-cell input; they respond only after the
  KC to MBON weights are scaled by hand (49b, 49c).
- A hand-set lesion of the Kenyon cells specific to the trained odour gives an odour-specific MBON drop of about 32%,
  which replicates on new trial seeds (49f, 49g). It needs knowledge of the other odour's response, so it is a
  diagnostic, not a learning rule.
- That MBON change does not reach the steering (DNa02) or walking (DNg100) neurons (49h), so a closed-loop choice
  test with the body (experiment 50) is not run.

[Experiment 49i](49i-paths.md) found short routes to all four descending neurons. [49j](49j-activity.md) found that MBON07 accounted for 48% of the net loss. Neither side passed the descending response criterion. [49k](49k-inputs.md) found a larger proportional loss on the left despite the higher right baseline.

[49l](49l-fresh.md) replicated the 32% MBON drop but failed to replicate the steering direction. [49n](49n-network.md) used activity and a direct reward signal to update KC weights without a hand-selected cell mask. Both reward assignments missed the required 30% output change.

[49w](49w-repeat.md) established a movement baseline for two distinct odour mixtures. Recorded commands turned the body correctly in 24/24 fresh trials and 46/48 including the first run. The shared odour component, BPN drive, diagnostic lesion, weight scale, gait and readout settings are hand-set. These are fixed-input replays.

[49x](49x-expression.md) tested count-based depression in that movement setup. Reward assignment affected MBON responses in the predicted direction but missed the output thresholds. Direct reward and delayed updates on recorded training activity remain necessary assumptions in these tests. [49y](49y-overlap.md) traced over 98% of the direct unrewarded input loss to KCs that fired for both odours. These KCs also supplied much of the intended change.

[49z](49z-context.md) retained the shared-cell contribution with an engineered local pattern detector. The rewarded target response fell by 53.64% for DM1 and 51.21% for DM4 with no change in the unrewarded totals. Protecting shared weights removed about 49 percentage points of each effect. The [half-intensity transfer](49za-transfer.md) passed pooled spike criteria with some interference. The mechanism uses stored trials, externally supplied reward and fixed timing. Biological plausibility remains unestablished.

[49zb](49zb-motor.md) located the first measured failure of reward-directed turning at DNa02. [49zc–e](learning.md) established a causal contribution to a downstream neural contrast while all four locomotion tests failed. [The relay audit](49zg-relays.md) found that structural proximity alone selected inactive or count-invariant sources. [49zh–i](49zh-active.md) found five active routes but only the direct-cell bypass qualified to drive a delayed turn. A [half-strength test](49zj-transfer.md) failed. [Mixed training with MBON inputs](49zk-mixed.md) passed on fresh half-strength records.

[49zl–q](49zq-replication.md) closed the body feedback loop using recorded brain responses. Independent single-response choice reached 39/40, although the weak left DM4 neural criterion failed. Averaging three observations passed all criteria with overlapping triplets. A continuously running brain then reached [7/8 single rewarded patches](49zr-live.md) and [8/8 correct first contacts with two sources](49zs-mixture.md). These small pilots use a supervised match readout and hand-set receptor steering. Next, separate sampling order from seed, test generalisation to fresh seeds and eliminate isolated pre-sampling before claiming mixture recognition. Biological acquisition and population work remain open.

[49zt–v](49zv-taste.md) tested an external one-encounter memory. A KC trace failed when the source moved sides. Pooling receptor counts by type enabled acquisition and reversal from live MN9 responses in two paired sequences.

[49zw–49zza](49zza-live-kc.md) varied the switch episode and included an unrewarded contact before the switch. Accumulating past outcomes improved return after an omission. The live test applied learned scales to existing KC outputs but used a reference to interpret them.

[49zzb–e](49zzc-live.md) removed the unmodified reference from the decision. A fixed supervised reader used only the spike counts of 30 MBONs. Correct physical contacts rose from 5/11 without updates to 8/11 in the acquisition and late reversal windows. Early acquisition failed. On all three misses, learning shifted evidence toward the intended odour but DM4 still won.


[49zzf–k](49zzh-transfer.md) increased modulation and passed the paired development test, then failed on fresh seeds. [49zzl](49zzl-right.md) used the spike counts of right MBONs for choice. It reached 11/11 intended patches in acquisition and late reversal, but missed one return and both histories switched early. The bilateral reader scored equally well on the same recorded window. A lower taste threshold introduced a false positive. [49zzn](49zzn-uncertain.md) found that withholding an update on uncertain taste spared the recorded memory in replay. This has yet to direct a live fly.

[49zzo](49zzo-stay.md) held sugar in place in matched branches of 49zzl. Both branches reached their own target in 4/5 late comparisons, with pre-taste equivalence verified.

[49zzp](49zzp-random.md) varied reward timing, layout and presentation order on four fresh neural histories. All eight late pairs tracked the correct reward, but only two histories returned after omission. The [input audit](49zzq-errors.md) located all five scored errors in the conversion from a positive input estimate to a wrong spike decision. Postponing the second change keeps attention on the failed stability criterion.

[49zzr–v](49zzt-cross.md) found a left-side advantage for DM1 in a selected set of errors and successes. Repeating the same inputs, averaging across orientations and subtracting a fixed side offset all missed their advancement criteria. [49zzw](49zzw-balanced.md) balanced location and order across eight fresh histories. Return after omission passed at 7/8. One history missed both late pairs, so the second change remains deferred.

[49zzx](49zzx-paths.md) found reliable DM1 responses at three right MBONs. All twelve selected motor routes lost reliability at a relay. The live reader bypasses these routes. [Late errors](49zzaa-late.md) retained a positive reward effect too small to win. [Memory removal](49zzz-reset.md) revealed a separate harmful effect at one immediate return. [Decay alone](49zzae-omission.md) reversed that choice and rescued another. On [fresh draws](49zzaf-retention.md), retaining more memory harmed both return and adaptation. A [paired spike fit](49zzag-paired.md) lost early accuracy. Keep the existing controller.

[49zzah](49zzah-reward.md) found background PAM spikes at physical contacts but no reliable sugar response. On [719 selected routes](49zzai-taste-paths.md), nine first relays carried taste information and none passed through step two. Reliable upstream taste detection and native dopamine recruitment are separate milestones.

[49zzaj](49zzaj-taste-check.md) found reliable bilateral CB0573 taste responses. On [four new live histories](49zzak-live.md) its labels agreed with MN9 on all 42 contacts. [Stay controls](49zzal-stay.md) passed 8/8 late comparisons. The [independent replication](49zzam-replication.md) failed one directional criterion. [Selected taste replays](49zzan-taste.md) rescued one late choice. [Layout swaps](49zzao-layout.md) implicated two MBON09 score contributions. [49zzap](49zzap-live.md) failed the same DM1 return criterion under both taste rules. [Both errors reversed](49zzat-return.md) when DM1 moved to the left. The [position correction](49zzaq-invariance.md) cost accuracy elsewhere. Keep the existing controller and defer a second change.

[49zzar–au](49zzau-baseline.md) localized a separate reward bottleneck. Six silent taste relays responded electrically to sugar but began well below threshold. [49zzav](49zzav-balance.md) reconstructed sustained negative input on all six. Temporarily removing 19 negative inputs to [left CB0114](49zzax-recurrent.md) restored selective spikes without activating its PAM08 target. The [direct connection](49zzay-pam.md) transmitted a small voltage rise. [Population screening](49zzba-recruitment.md) identified 137 silent targets without active positive input on sugar. [49zzbc](49zzbc-sources.md) found opposing drive upstream of 80 of them. The diagnostic remains outside the live controller.

[49zzbd](49zzbd-convergence.md) traced concentrated negative input to two APL neurons. Subtracting the strongest root's measured input made net counts positive about equally often on sugar and empty contacts. [49zzbe](49zzbe-apl.md) found no selective crossings after removing those events in replay.

[Whole-network screening](49zzbf-reach.md) and [input analysis](49zzbg-net.md) identified seven silent relays with positive aggregate drive. [Left CB0643](49zzbh-voltage.md) responded electrically on every sugar pair. [Removing inhibition](49zzbi-ceiling.md) and [aligning intact trains](49zzbj-trains.md) in offline bounds still left it below threshold. [Fourfold positive drive](49zzbk-strength.md) enabled selective crossings in replay only. The live controller remains unchanged.

[LB4b](49zzbl-lb4b.md) is a directly stimulated sensory cell in a left-only reference panel. [Distributing stimulation across sides](49zzbn-balanced.md) preserved bilateral CB0573 detection but weakened MN9. CB0573 distinguished two annotated taste subtypes on [the original](49zzbp-specificity.md) and [separate histories](49zzbs-replication.md). [Temporarily disconnecting both CB0473 cells from both CB0573 cells](49zzbu-pair.md) removed seven of eight positive detections. No reliable native PAM signal or improved navigation follows from this sensory result alone.

The [two receptor subsets](49zzbv-subsets.md) both retained detection. [49zzbw](49zzbw-live.md) found 22/24 acquisition and 9/16 late pairs for CB0573 versus 13/24 and 0/16 for MN9. Neither passed all gates.

[Error tracing](49zzbx-errors.md) ruled out the single false alarm as a complete explanation. [Dropping MBON09](49zzby-transfer.md) and [symmetric sampling](49zzbz-sniff.md) missed their transfer criteria. [Stored KC memory](49zzcb-memory.md) favored the target on all unaffected errors. A [reference-based reader](49zzcd-efficacy.md) recovered many choices on frozen observations. [49zzce](49zzce-control.md) passed all gates on eight fresh live histories with the engineered control, which requires access to pre-learning weights.

[Both readers retained identical memories](49zzcf-advantage.md). Their differences on scored choices came from errors on right DM1. A [32-feature model](49zzcg-proxy.md) learned to approximate the reference score from spike counts. [49zzch](49zzch-live.md) found 24/24 acquisition, 8/8 returns and 16/16 late pairs for the spike-only proxy. The original also reached 16/16 late pairs, so the comparative gate failed. [49zzci](49zzci-repeat.md) replicated proxy acquisition and late performance on fresh histories. One fewer return after omission blocked replacement despite three more late pairs.

[Second reversals](49zzcj-second.md) and [matched omissions](49zzcn-hidden.md) produced identical first returns. Only the reversal produced a second miss. [Memory interventions](49zzck-necessity.md) showed that the second update was required for the next choice in all eight matched cases. [Right MBON07](49zzcl-contributions.md) carried most of the score change. An [automatic switch](49zzcm-omission.md) would lose correct returns after one-off omissions. The learner still uses hand-set plasticity and resets fast state between episodes.

[Independent three-arm histories](49zzco-fresh.md) reached 14/16 late triples. [Correcting false reinforcement](49zzcq-correction.md) rescued both delayed walks. A [two-spike detector](49zzcs-validation.md) reached 16/16 on new histories where both rules classified the recorded contacts perfectly. The default remains unchanged. [PAM groups](49zzct-pam.md) lacked a reproducible response. The only [positive two-edge relay](49zzcv-targets.md) from CB0573 to the recorded PAM cells, left CB0631, was silent under both panels. [Input accounting](49zzcx-competition.md) and [native voltage](49zzcy-voltage.md) show that the relay remained far below threshold.

[Timed input reconstruction](49zzcz-timing.md) identified opposing contributions at CB0631. [Removing all negative arrivals in fixed replay](49zzdb-ceiling.md) crossed threshold for both panels. [Positive reachability](49zzdd-reach.md) found no sustained positive route to PAM. [Signed paths](49zzde-signed.md) reached five silent PAM08 cells via CL129. One [right PAM08](49zzdg-pamvoltage.md) showed a small reproducible voltage decrease. The next priority is transient activity in PAM cells with existing spiking.

[Transient PAM signals](49zzdh-transients.md) failed replication. [Contact reseeding](49zzdj-noise.md) confirmed strong panel separation in CB0573 only. [CRE011 and SMP177](49zzdm-sources.md) supplied the leading positive inputs to eight active PAM cells. All four sources were [active before contact](49zzdn-before.md) and [remained active after odour withdrawal](49zzdq-withdrawal.md). Receptor refractory settings remain a control to test before interpreting that persistence.

The original withdrawal retained an artificial 50 Hz walking input. [Switching that input off](49zzds-walking.md) and [restoring all refractory periods](49zzdt-cold.md) left the four leading cells active for the tested three seconds despite silent cold starts. [Interrupting 219 recurrent edges](49zzdv-interrupt.md) into those cells temporarily suppressed ongoing PAM firing. This establishes dependence of background activity in the model. The [terminal test](49zzdw-terminals.md) silenced all recorded PAM cells without revealing a taste contrast. A [mask correction](49zzec-scope.md) added one recurrent link. The [220-edge repeat](49zzed-repeat.md) confirmed suppression and recovery.

The [corrected screen](49zzeb-fixed.md) traced two CB0542 inputs to left CB0546. Its [native voltage](49zzea-native.md) distinguishes the two taste panels but never reaches threshold. A [passive replay](49zzee-gain.md) predicts selective recruitment at an artificial eightfold gain. [Live validation](49zzef-live.md) matched all 32 first spikes and 32 silent controls. The six left PAM targets remained silent. A further [32× output gain](49zzeg-gap.md) was the first successful grid value in passive replay and was left out of the model.

[Native positive inputs](49zzeh-convergence.md) could not recruit those targets from rest even without inhibition. [Population screening](49zzei-population.md) found 11 possible LB3c crossings and [no selective rescue](49zzej-overlap.md). Two silent [DPM sources](49zzek-coverage.md) reached 58 of 109 cells with positive edges but no positive arrivals. [Tracing both sides](49zzel-dpm.md) found no DPM spikes in 64 matched contacts. [Measured state](49zzem-native.md) explained all 11 false predictions from neutral starts. Same-side APL inhibition drove extreme model voltages, and neither side consistently distinguished the panels. [Reducing APL in fixed replay](49zzen-apl.md) failed to separate the panels on either side.

A [paired population test](49zzer-distance.md) detected transferable taste information two connections upstream of PAM, even without CB0573. It failed among direct inputs. [Count matching](49zzes-matched.md) preserved this difference. The [weighted projection](49zzev-dilution.md) diluted the contrast with other trial variation. Of [69 regions](49zzew-regions.md), GNG alone passed. The [leading signal](49zzey-lal119.md) decreased input to silent right LAL119. [Restricting to active recipients](49zzez-active.md) yielded no passing comparison.

On [16 held-out histories](49zzfa-transfer.md) the two-hop population and GNG input to right LAL119 each distinguished 16/16 paired contacts. Direct PAM inputs scored 9/16 and the 51 GNG recipient outputs scored 12/16. Right LAL119 never fired. [Single-contact scoring](49zzfb-single.md) gave 32/32 correct upstream classifications with [16/16 omissions rejected](49zzfc-absence.md).

[Left CB0480](49zzfd-sources.md) distinguished the full panels in 100 ms. On [new contact seeds](49zzff-dose.md), only the existing late bilateral CB0573 criterion passed across all input rates and receptor subsets. It detected 63/64 LB3c contacts and rejected all 80 controls. [Right CB0499](49zzfl-later.md) distinguished the archived taste panels, but its [short excitatory routes](49zzfm-routes.md) stopped before PAM. Compare bilateral CB0573 routes on the same contacts next. These are sensory readouts. Native reward acquisition and action selection remain open.
