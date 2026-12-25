# Phase 0 close-out (started 25 December 2026)

Goal: finish Phase 0 honestly before any learning is added: conclude the open DNg100 audit (experiments 25-31),
record what the substrate does and does not support, and fill the empty docs.

## Finding from the audit data (no new simulation)

`neurons.csv.gz` (FlyWire Codex, v783) has no neurotransmitter label for **19,658 of 139,255 neurons (14%)**
(`nt_type` empty, `nt_type_score` 0). `build_flywire_network` maps an empty label to sign 0, so these neurons'
outputs are silent: 251,620 connections, **3,725,271 synapses**. They can still fire, and in experiment 31 several
of the most active neurons in the brain are among them (for example 720575940614956072 at 287 Hz, and the two
large hubs 720575940632403986 and 720575940616758322, with 15,718 and 6,846 output synapses).

`connections_princeton.csv.gz` does give a label to every outgoing row of these neurons, and one label per
neuron (checked over all rows). For the 119,597 neurons that do have a neuron-level label, the connection-level
label agrees with it in 100% of neurons. By the connection table the silent neurons are ACH 11,884, GLUT 3,121,
GABA 2,372, SER 414, DA 207, OCT 34. (Why Codex leaves the neuron-level label empty for them was not checked; it
is likely a confidence threshold, so these labels are less certain than the rest.)

So the current substrate removes about 7% of all synapses, including some inhibitory hubs, by a data-handling
choice rather than a modelling decision. This may contribute to the regime transitions documented in
`dynamics_fidelity.md` and to the difference from the Shiu et al. response (MN9 about 128 vs 67 spikes/s at
100 Hz). That is a hypothesis; experiment 32 tests it.

## Experiment 32 (diagnostic, written before running)

`experiments/00_connectome_validation/32_unlabelled_nt_diagnostic.py`. The sugar frequency validation
(21 reference sugar GRNs, 20 present; 1 s; 10 trials; same seeds as `validate_sugar_frequency.py`) at
20, 60, 80, 100 and 160 Hz, in two conditions:
  A. default substrate (unlabelled neurons silent), which should reproduce `results/sugar_frequency_summary.csv`;
  B. unlabelled neurons take their connection-level label (`nt_fill_from_connections=True`).
Reported, not judged against a threshold: MN9 rate, active neurons and total spikes per frequency; whether the
60-100 Hz recruitment collapse remains; MN9 at 100 Hz against the Shiu reference (67.0 ± 6.7 spikes/s).
The default stays unchanged whatever the result; a change of default is Joel's decision.
Next, only if B changes the dynamics substantially: rerun the two-fly DNg100 baseline (experiment 26) under B.

## Experiment 32 result (25 Dec 2026)

Condition A reproduces `results/sugar_frequency_summary.csv` exactly at every frequency. Condition B:

| Hz | MN9 A | MN9 B | active neurons A | active neurons B | total spikes A | total spikes B |
|---:|---:|---:|---:|---:|---:|---:|
| 20 | 30.8 ± 12.2 | 14.4 ± 10.1 | 3,573 ± 112 | 2,101 ± 640 | 66,633 | 19,661 |
| 60 | 100.0 ± 6.4 | 88.7 ± 6.4 | 3,472 ± 95 | 634 ± 63 | 68,073 | 13,251 |
| 80 | 120.1 ± 5.9 | 101.2 ± 7.3 | 2,271 ± 1,105 | 573 ± 24 | 39,235 | 16,043 |
| 100 | 127.9 ± 7.1 | 110.8 ± 4.8 | 807 ± 50 | 557 ± 23 | 26,391 | 18,055 |
| 160 | 145.2 ± 6.9 | 122.8 ± 5.9 | 787 ± 20 | 575 ± 20 | 31,061 | 22,379 |

- The 60-100 Hz recruitment collapse (and its very large variance at 80 Hz) is gone under B: from 60 Hz on the
  network stays in one restricted regime. The collapse documented in `dynamics_fidelity.md` is therefore largely a
  consequence of the silent unlabelled neurons, not only of the glutamate sign.
- MN9 at 100 Hz moves from 127.9 to 110.8 spikes/s, towards but still far above the Shiu reference (67.0 ± 6.7).
  The unlabelled neurons explain part of the difference, not all of it.
- At 20 Hz B is still variable (2,101 ± 640 active neurons), so a low-input transition remains.
Next (as planned): experiment 33, the two-fly baseline of experiment 26 under A and B.

## Experiment 33 blocked (25 Dec 2026)

Experiments 25-31 (and 33) read `../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv`
(Schlegel et al., github.com/flyconnectome/flywire_annotations) to find the Orco ORNs. That folder, and the Shiu model
folder used by `validate_shiu_substrate.py` (`~/Desktop/Drosophila_brain_model`), are no longer on this machine.
Experiment 33 waits for the annotation file. Note: that file's `top_nt` column gives every neuron a transmitter
(averaged over its presynapses), which would be an independent check on the connection-level labels used in B.

## Label check and condition C (added 25 Dec 2026, before running C)

With the annotation table downloaded (31.7 MB, flyconnectome/flywire_annotations, main branch, 25 Dec 2026):
for neurons labelled in `neurons.csv`, Schlegel et al.'s `top_nt` agrees with the label in 94.9% of neurons; for the
18,028 unlabelled neurons that have both, it agrees with the connection-level label in only **63.7%**, and its
confidence is low (median 0.45 vs 0.72). The unlabelled neurons are uncertain predictions, so B is one guess.
**Condition C** labels them with `top_nt` instead. Reading (stated now): a conclusion holds only if B and C agree.
Experiment 33 is run under A, B and C.

## Experiment 33 result (25 Dec 2026): the silent neurons do not explain the DNg100 failure

Condition A reproduces experiment 31's printout exactly (Fly A: 2/20 walking steps, DNg100 3+3 spikes; Fly B: 3/20,
3+1). Under B and C, DNg100 is just as silent (B: 1/20 and 0/20 walking steps; C: 2/20 and 1/20; 0-4 DNg100 spikes
per fly over 20 steps). B and C agree, so by the stated rule: **making the unlabelled neurons active does not
rescue walking.** DNA02 (steering) activity falls under both (from 51-73 to 4-21 spikes).

Identification with the annotation table: the two strongest inhibitory inputs to DNg100 in experiment 31 are the
**DNge054 pair** (descending, GABA, one per side; about 60% of DNg100's active inhibitory event weight late in the
trial). The most active silent neurons are antennal-lobe local neurons (v2LN30, il3LN6, lLN2X04), driven by the
Orco ORN stimulation, with low-confidence transmitter predictions (0.29-0.36).

## Experiment 34 (written before running)

Experiment 33 under A with only the DNge054 -> DNg100 connections set to zero (`34_dnge054_ablation.py`), and, as a
reference, experiment 27 (all inhibitory inputs to DNg100 removed), which had not been saved before.
Reading (stated now): if DNg100 is active in at least 10 of 20 steps in both flies with only DNge054 removed, the
DNge054 pair is the main cause of the walking failure in this model; if not, the inhibition is distributed.
This is a diagnostic. It does not change the model.

## Experiment 34 result, and condition C of experiment 32 (25 Dec 2026)

| condition | connections removed | DNg100 spikes (L+R), fly A / fly B | active walking steps A / B | displacement A / B |
|---|---:|---|---|---|
| baseline (exp. 33 A) | 0 | 6 / 4 | 2 / 3 | 0.03 / 0.02 |
| DNge054 -> DNg100 only (exp. 34) | **4** | **88 / 88** | **20 / 20** | 0.44 / 0.44 |
| all inhibitory inputs to DNg100 (exp. 27) | 239 | 274 / 274 | 20 / 20 | 1.37 / 1.37 |

By the stated rule: **the DNge054 pair is the main cause of the walking failure in this model.** Removing its four
connections onto DNg100 (out of 239 inhibitory ones) restores the walking command in every step of both flies.
The remaining inhibition still limits DNg100 to about a third of its rate with all inhibition removed.
Not established: whether DNge054 inhibits DNg100 in the real fly, and why it is driven so strongly here (its
transmitter prediction is GABA with confidence 0.55-0.62). This is a property of the model to check against the
literature and the male CNS connectome before any biological claim.
Caveat: in both ablations the two flies give the same DNg100 counts; their DNA02 counts differ, so the runs are not
identical, but whether the two flies' stimulus noise is independent should be checked.

Experiment 32 condition C (Schlegel `top_nt` for the unlabelled neurons) agrees with B: the 60-100 Hz collapse is
gone (active neurons 656 ± 177 at 60 Hz, 553 ± 17 at 80 Hz, 562 ± 14 at 100 Hz), and MN9 at 100 Hz is 110.3 ± 7.8
spikes/s (B: 110.8; A: 127.9; Shiu reference 67.0). B and C agree, so this conclusion holds.

## Phase 0 conclusions so far

1. The simulator reproduces Shiu et al. on their substrate (MN9 66.8 vs 67.0 spikes/s).
2. On the current FlyWire v783 Codex substrate, 14% of neurons have no transmitter label and are silent by default.
   Giving them a label by either source removes the 60-100 Hz recruitment collapse and lowers MN9 by about 17
   spikes/s; the remaining gap to Shiu is not explained.
3. The two-fly walking failure is not caused by the silent neurons; it is caused mainly by one inhibitory descending
   pair (DNge054) acting on the walking command DNg100.
4. Open decision (Joel's): whether the default should label the unlabelled neurons, and with which source.

## Related work to check before writing up (found 25 Dec 2026, not yet read in full)

- DNg100 (= BDN2) is a known command neuron for forward walking; Pugliese et al. 2025 (bioRxiv
  10.1101/2025.09.12.675944) simulate the connectome downstream of DNg100 and find a three-neuron walking CPG.
- "How much of fly walking is written in the wiring?" (arXiv 2609.38665): fixed-weight leg-motor models driven only
  through DNg100.
- A brain-and-cord connectome ("Distributed control circuits across a brain-and-cord connectome") and the male CNS
  connectome (Berg et al. 2026, Cell) would let the walking readout go through the nerve cord instead of a
  simulation-level rule.
- Other public FlyWire whole-brain simulators (e.g. github.com/AnMaLeNo/flywire-sim,
  github.com/thinkofuture/digital-fly-flywire-findings): ProtoFly's write-up must say what it adds.
- No literature found yet on DNge054 inhibiting DNg100; a biological claim would need it.

## Experiment 35 result (25 Dec 2026): odour input switches DNge054 on and DNg100 off

One brain, default substrate, 1 s, 5 seeds; BPN 50 Hz; all 1,529 Orco ORNs at the given rate (as in exp. 26/33).

| condition | active neurons | DNg100 L+R, 100-1000 ms | DNge054 R+L, 100-1000 ms |
|---|---:|---:|---:|
| BPN only | 3,846 | 167 | 1 |
| BPN + ORNs 25 Hz | 7,206 | 1 | 173 |
| BPN + ORNs 50 Hz | 7,530 | 0 | 177 |
| BPN + ORNs 100 Hz | 8,224 | 0 | 176 |
| ORNs 100 Hz only | 8,104 | 0 | 178 |

Odour input acts as a switch: already at 25 Hz DNge054 fires at about 90 Hz per neuron and DNg100 stops; without
odour DNg100 runs at about 84 Hz and DNge054 is silent. Structure: Orco ORNs reach DNge054 in 2 excitatory steps
(DNg100 in 3); BPN reach DNg100 directly. DNge054's main excitatory inputs by synapses are antennal mechanosensory
and AMMC-related types (BM_Ant, SAD040, SAD094), LPLC4 (looming) and ascending neurons; under odour its strongest
active driver is **AL-AST1** (antennal lobe to antennal mechanosensory centre).
Likely issue: driving every Orco ORN at once is not an odour; real odours activate a few glomeruli.

## Experiment 36 (written before running): odour-like glomerular input

As experiment 35, BPN 50 Hz plus 100 Hz to the ORNs of a few glomeruli only (sets approximate, to verify):
vinegar core {DM1, VA2}; vinegar broad {DM1, DM2, DM4, DP1m, VA2, VM2}; geosmin {DA2}; cVA {DA1}.
Reading: walking survives an odour if mean late DNg100 (L+R) >= 40 spikes and DNge054 (R+L) <= 10.

## Experiment 36 result (25 Dec 2026)

| odour set | ORNs | DNg100 late (L+R) | DNge054 late (R+L) | walking survives |
|---|---:|---:|---:|---|
| vinegar core {DM1, VA2} | 135 | 12.4 | 115.0 | no |
| vinegar broad (6 glomeruli) | 298 | 3.6 | 115.0 | no |
| cVA {DA1} | 126 | 8.2 | 138.0 | no |
| geosmin {DA2} | 38 | 174.8 | 1.4 | yes |

Confound: DA2 has far fewer ORNs. **Experiment 37 (written before running):** 38 ORNs per glomerulus (lowest
root IDs) for DM1, VA2, DA1, DA2, DL5, VM2, same rule. If all glomeruli at 38 ORNs keep walking, the switch depends
on the number of active ORNs; if some glomeruli still switch it off at 38 and others do not, it depends on identity.

## Experiment 37 result (25 Dec 2026, condition A): glomerulus identity, not size, decides

| glomerulus (38 ORNs) | DNg100 late (L+R) | DNge054 late (R+L) | walking survives |
|---|---:|---:|---|
| DM1 | 10.4 | 117.2 | no |
| VA2 | 16.8 | 106.6 | no |
| DA1 | 4.6 | 134.2 | no |
| DL5 | 4.6 | 119.6 | no |
| DA2 | 172.2 | 1.4 | yes |
| VM2 (37 ORNs) | 164.4 | 2.0 | yes |

By the stated rule, the switch depends on which glomerulus is active. Wiring: AL-AST1 (2 cholinergic neurons) gets
810 synapses directly from DA1 ORNs and none from the other five; from all of them its largest two-step inputs come
through antennal-lobe local neurons il3LN6 and v2LN30, which are **unlabelled and therefore silent in condition A**.
So condition A's routes into AL-AST1 differ from what the anatomy suggests, and the result must be checked under C
(same rule as before: a conclusion holds only if it survives the label choice). Experiment 37 rerun under C started.

## Experiments 37 and 35 under condition C (25 Dec 2026): the glomerulus effect does not survive; the switch does

Experiment 37 under C (unlabelled neurons take Schlegel `top_nt`): every glomerulus at 38 ORNs switches walking off
(DNg100 late 7-8 spikes for DM1, VA2, DA1, DL5, VM2; DA2 55.8 with DNge054 102.6, failing the rule). The DA2/VM2
exception under A came from the silent local neurons, so **"which glomerulus" is not a robust result**.
Experiment 35 under C: without odour the walking command works (DNg100 about 72 Hz per side, DNge054 silent); any
odour input, from 25 Hz on, switches DNge054 on (85-95 Hz) and DNg100 off, as under A.

**Robust conclusion (holds under A and C):** in this whole-brain LIF model, odour input of any kind tested (all Orco
ORNs from 25 Hz, or one glomerulus of 38 ORNs at 100 Hz) recruits the DNge054 pair and abolishes the DNg100 walking
command; removing DNge054's four connections onto DNg100 restores walking (exp. 34). Real flies keep walking, and
walk upwind, in attractive odours such as vinegar, so this is most likely a **fidelity limit of the model**, not a
behaviour to reproduce. Candidates (not yet tested): no spike-frequency adaptation (ORNs and PNs adapt strongly in
real flies), the very strong input weight (each Poisson input spike forces an ORN spike), and missing neuromodulation.

## Experiment 38 (written before running): spike-frequency adaptation

Optional adaptation in the LIF model (`adaptation_tau`, off by default; per-neuron increment `d_a`, 0 unless set):
on each spike a += d_a; a decays with tau_a = 200 ms and is subtracted from the membrane drive. Scopes: `olf` (ORNs,
AL projection neurons, AL local neurons: 3,396 neurons) and `all` (every neuron). d_a = 0.25, 0.5, 1.0 mV, plus
d_a = 0 as a check that the adaptive model reproduces experiment 35 exactly. Inputs: BPN only, BPN + all Orco ORNs
at 25 Hz and at 100 Hz; 5 seeds, 1 s. Default substrate (A); a positive result is then repeated under C.
Reading (same rule as before): adaptation rescues walking if, with odour, DNg100 late (L+R) >= 40 and DNge054 late
(R+L) <= 10, while without odour DNg100 late stays >= 40. If it rescues walking only at a d_a so large that BPN-only
walking also fails, it is reported as no rescue.

## Experiment 38 result (25 Dec 2026)

d_a = 0 reproduces experiment 35 exactly. Late spikes, mean of 5 seeds (DNg100 L+R / DNge054 R+L):

| adaptation | BPN only | BPN + ORNs 25 Hz | BPN + ORNs 100 Hz |
|---|---|---|---|
| none | 167 / 1 | 1 / 173 | 0 / 176 |
| olfactory neurons, 0.25 mV | 171 / 1 | 2 / 159 | 1 / 167 |
| olfactory neurons, 0.5 mV | 163 / 2 | 10 / 137 | 4 / 157 |
| olfactory neurons, 1.0 mV | 170 / 1 | 46 / 101 | 10 / 139 |
| all neurons, 0.25 mV | 164 / 0 | 26 / 125 | 15 / 139 |
| all neurons, 0.5 mV | 137 / 0 | 68 / 87 | 46 / 105 |
| all neurons, 1.0 mV | 83 / 0 | 76 / 49 | 60 / 68 |
| all neurons, 2.0 mV | 41 / 0 | 45 / 23 | 47 / 37 |

**By the stated rule, adaptation does not rescue walking**: wherever odour leaves DNg100 at 40 or more, DNge054 is
still above 10. Descriptively, adaptation in all neurons turns the all-or-none switch into a graded effect: at
1.0 mV odour lowers the walking command by about 10% (25 Hz) and 28% (100 Hz) instead of abolishing it, but
BPN-only walking is then already halved, and at 2.0 mV odour no longer lowers it at all because everything is
damped. Adapting only olfactory neurons is not enough. So the switch is not explained by missing adaptation alone.

## Phase 0, where the walking question stands

Robust (A and C): odour input recruits DNge054 and silences DNg100 in this model, unlike real flies; four
connections carry the effect; adaptation weakens it only by damping the whole brain. Not explained: why AL-AST1 /
DNge054 dominate. Next candidates, none run: a weaker sensory input weight than 250 x w_syn, odour with wind
(mechanosensory) input, and checking DNge054's role in the literature and in the brain-and-cord connectome (BANC).

## Experiment 39 (written before running): odour at 2, 5 and 10 Hz to all Orco ORNs, BPN 50 Hz, default model.
Reading: the switch has a threshold below 25 Hz if DNg100 late (L+R) >= 40 and DNge054 <= 10 at some of these rates.

## Experiment 39 result (25 Dec 2026): no threshold

| Orco ORN rate | DNg100 late (L+R) | DNge054 late (R+L) |
|---|---:|---:|
| 2 Hz | 16.4 | 105.2 |
| 5 Hz | 9.8 | 119.8 |
| 10 Hz | 2.0 | 144.6 |

Even 2 Hz switches walking off. Real ORNs fire spontaneously at a few spikes per second without any odour
(order of magnitude from memory of de Bruyne et al. 2001; to verify), so in this model ordinary background olfactory
activity alone would be enough to stop walking. This strengthens the reading that the DNge054 recruitment is a
fidelity limit of the whole-brain LIF model as used here, not an odour response.

## Experiment 40 (written before running): which route carries odour to DNge054?

One lesion per run, default substrate, BPN only / BPN + Orco ORNs 25 Hz / 100 Hz, 3 seeds, 1 s:
none; outputs of AL-AST1 silenced; DNge054 outputs silenced; SAD040, PLP096, DNb05 each silenced; those four
(AL-AST1, SAD040, PLP096, DNb05) together; and glutamate made excitatory everywhere.
Reading: a lesion "carries" the effect if with odour DNg100 late (L+R) >= 40 and DNge054 late <= 10, while BPN-only
DNg100 stays >= 40. Lesions of a cell type are diagnostic, not a model fix.

## Experiment 40 result (25 Dec 2026)

DNg100 late (L+R) / DNge054 late (R+L), mean of 3 seeds; no-odour DNg100 stays 159-174 for every cell-type lesion.

| lesion | ORNs 25 Hz | ORNs 100 Hz |
|---|---|---|
| none | 1 / 173 | 0 / 175 |
| AL-AST1 outputs | 12 / 103 | 58 / 79 |
| SAD040 | 3 / 149 | 2 / 154 |
| PLP096 | 36 / 102 | 23 / 104 |
| DNb05 | 5 / 157 | 1 / 163 |
| AL-AST1 + SAD040 + PLP096 + DNb05 | **173 / 0** | **183 / 0** |
| DNge054 outputs (it still fires) | 184 / 168 | 190 / 176 |
| glutamate excitatory | 360 / 71 | 351 / 80 (brain runs away: 15,700 neurons active without odour) |

Odour reaches DNge054 through several parallel excitatory routes; no single one carries it, the four together do.
Literature: Minnick et al. 2026 (arXiv 2610.33881) run the same LIF model on BANC in NeuroMechFly with odour input
and report that the antennal-lobe projection/local-neuron loop sustains itself (cholinergic local neurons read as
excitatory) and that 67% of Kenyon cells fire; their matched variant scales cholinergic local-neuron output onto
projection neurons by 0.15. They drive walking through the body's hybrid controller and DNs (DNp09, DNa01/02), and do
not report DNg100 or DNge054. Eon Systems describe their olfactory input as "decorative" for behaviour.

## Experiment 41 (written before running): Minnick et al.'s antennal-lobe fix

Cholinergic ALLN -> ALPN weights x 0.15 (and x 1 as the check), under A and under C (in C, 37 more local neurons
become cholinergic). Conditions as exp. 40 plus a pulse (ORNs 100 Hz for 300 ms, then off). Same walking rule;
the pulse tests self-sustained activity: number of neurons still active after 600 ms.

## Experiment 41 result (25 Dec 2026): the antennal-lobe fix does not rescue walking

DNg100 late (L+R) / DNge054 late (R+L), 3 seeds; "after 600 ms" = neurons spiking in 600-1000 ms.

| substrate, ALLN(ACh)->ALPN scale | BPN only | ORNs 25 Hz | ORNs 100 Hz | pulse (ORNs off at 300 ms): DNg100 / after 600 ms |
|---|---|---|---|---|
| A, 1 | 168 / 1 | 1 / 173 | 0 / 175 | 7 / 4,481 (BPN only: 3,375) |
| A, 0.15 | 168 / 1 | 3 / 164 | 2 / 176 | 10 / 4,283 |
| C, 1 | 141 / 2 | 3 / 163 | 0 / 189 | 4 / 6,679 (BPN only: 2,456) |
| C, 0.15 | 141 / 2 | 7 / 172 | 0 / 187 | 8 / 5,291 |

Scaling the cholinergic local-neuron loop (Minnick et al.'s matched variant) does not change the walking result.
The pulse shows that odour-driven activity outlasts the odour: 700 ms after the ORNs stop, about 1,100 (A) to
4,200 (C) more neurons are active than with BPN alone, and walking does not return. The scaling reduces that
persistence only modestly, so it is sustained elsewhere as well.
DNge054's transmitter label is the least certain of the key neurons (GABA 0.56 / 0.63, no experimental label); its
second choice is glutamate (0.31 / 0.32), also inhibitory in this model, acetylcholine only 0.04-0.11. So the label
uncertainty does not offer a principled alternative.

**Phase 0 conclusion on walking (A and C):** odour input of any tested strength or glomerulus recruits DNge054
through at least four parallel excitatory routes, the recruited activity outlasts the odour, and DNge054's four
connections onto DNg100 then silence the walking command. Adaptation, a weaker odour, a size-matched glomerulus,
and the published antennal-lobe correction do not change this. This is a property of the whole-brain LIF model as
used here, not a demonstrated behaviour of flies. The model can walk in odour only with an explicit, reported
lesion, or once motor control passes through a nerve cord and body (Minnick et al. use BANC + NeuroMechFly).

## Noise independence of the two flies (25 Dec 2026)

Both brains are built after one global `seed(42)` and run in turn, so their Poisson inputs come from different parts
of one random stream. In the DNge054 ablation both flies had the same DNg100 total (88) and displacement (0.44),
but different steering (DNa02 spikes per step differ; total turning 0.54 vs 0.41 rad). So the noise is independent;
the equal DNg100 totals reflect a saturated, nearly regular DNg100 rhythm under BPN drive, not shared noise.
(Checked from results/exp34_A.log; a per-step DNg100 comparison would make this firmer.)
