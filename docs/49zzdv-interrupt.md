# 49zzdv · Does recurrent input to the four leaders maintain ongoing PAM spikes?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before recording

Repeat all 16 49zzdt withdrawals under default refractory settings and with all Poisson sources off. Use the archived 49zzdt histories as controls. Verify the exact pre-contact stream and whole-brain spike events for the first 1000 ms after contact. From 1000 through 2000 ms set to zero only positive synaptic weights from the 1,620 primary 49zzdu component members into the four leading CRE011 and SMP177 roots, excluding self-links and modified KC sources. Include structurally present edges even if silent in a prior window. Verify live weights and endpoints, positive edge coverage of each leader, absence of any PAM target, and exact restoration before continuing to 3000 ms. Delayed arrivals use the weights in effect at arrival.

Compare paired final 500 ms of each second to the matched baseline. For the intervention require ≥75% reduction in each leader and ≥50% reduction in the eight active PAM targets together, each on ≥7/8 histories with ≥3/4 per initial reward in each cohort. Require ≥75% of control activity retained in the rest of the component excluding leaders and the eight targets under the same gates to distinguish broad collapse. Count only nonzero baselines for ratios and treat zero controls as failures. For recovery require each leader and the eight PAM targets together to reach ≥50% of control at 2500–3000 ms under the same gates. Report individual PAM counts, all recorded PAM, CB0573 and whole-brain responses. If ongoing PAM activity falls and the rest of the component persists, test a narrower terminal intervention during taste before claiming functional improvement. No learning or default graph change.

## Results

All intervention and recovery gates passed. The first second matched every control spike. The interruption removed 219 positive edges into the four leading cells (76 and 42 into right and left SMP177, 57 and 44 into right and left CRE011). No PAM cell was targeted. All weights were restored exactly. The initial scorer mistakenly included the arm label in a numeric grouping check. Excluding that label fixed the audit on unchanged recordings.

| Group | bp control / cut | bs control / cut | bp control / restored | bs control / restored |
|---|---:|---:|---:|---:|
| Four leaders | 1,814 / 1 | 1,795 / 2 | 1,836 / 1,825 | 1,779 / 1,841 |
| Eight previously active PAM cells | 319 / 0 | 333 / 0 | 365 / 331 | 300 / 341 |
| All 307 PAM cells | 319 / 0 | 334 / 0 | 365 / 331 | 300 / 341 |
| Remaining component | 274,622 / 243,562 | 276,820 / 242,764 | 272,260 / 275,716 | 273,518 / 271,941 |
| Whole brain | 665,148 / 613,674 | 676,897 / 608,552 | 646,115 / 665,655 | 662,103 / 642,580 |

Counts sum over eight histories in each cohort, measured at 1.5–2 s and 2.5–3 s. Both detectors stayed silent. All four leading cells met both reduction and recovery gates in every history. The eight-cell PAM population met both gates in every history, although some individual cells had low or zero control counts. Remaining component activity exceeded 75% of control in every history.

The result supports dependence of ongoing PAM firing on this input bundle in the post-withdrawal simulation. It does not show that these synapses directly relay reward, that one source is necessary, or that cutting these edges improves learning. The next test targets only the direct synapses onto active PAM cells during the matched taste protocol.

Run the two cohort commands as in 49zzdt with `--odour-drive interrupt`, then `.venv/bin/python experiments/05_learning/49zzdv_interrupt.py`. [Edges](49zzdv-edges.csv) · [Half-second bins](49zzdv-bins.csv) · [Summary](49zzdv-summary.csv). The primary gates apply to the individual leaders, pam and rest rows. Other rows are descriptive.
