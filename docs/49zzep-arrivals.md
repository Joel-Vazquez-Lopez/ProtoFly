# 49zzep · Are there brief panel signals in direct PAM afferents?

## Plan before analysis

Use the 64 intact 49zzdh and 49zzdj contact archives, all 1,747 fixed presynaptic sources of the 307 PAM cells in 49zzeb, and the two CB0573 detectors as positive controls. Keep the 1.8 ms delay and analyze only post-contact emissions that can arrive during the contact. Compare counts in ten 100 ms arrival bins starting at zero, plus first arrival time censored at 200 ms. Reconcile source counts against 49zzeb late emissions and CB0573 against the 49zzdj detector result. Verify source and target identities. Analyze all direct fixed contacts including inhibitory links, without fitting a classifier.

Freeze the source, bin or latency, and direction on original bp. Require a mean difference of ≥1 spike or ≥10 ms, ≥7/8 strict wins with ≥3/4 per initial reward, then repeat unchanged on original bs and both reseeded sets. Require mean magnitude strictly above the within-panel mean absolute change across seeds for each cohort and each seed. Report attrition at each stage, same-bin transfer and source counts, and counts of affected targets by hemisphere. Favor earlier arrival or increased excitation and later arrival or decreased inhibition on LB3c. A replicated source merits timed input decomposition at its strongest edge before testing live intervention. If none pass, assess where contrast disappears across the input populations rather than assigning new weights. This is a retrospective screen with repeated histories and multiple comparisons.

## Results

Eight of 17,470 count comparisons from seven direct sources met the original bp criteria. Zero transferred to original bs. None of the 1,747 latency comparisons passed the first cohort. There were no final target hits in either hemisphere. Both CB0573 detectors passed the latency test and 17 of 20 detector count comparisons passed all gates. Thus the same timing tests could recover a contrast at the detectors.

Bin indices 0–9 represent 100 ms delayed count windows. Index 10 reports the LB3d minus LB3c first-arrival time in ms. The two detector controls are included separately. Run 49zzep_arrivals.py. [Replay](49zzep-replay.npz) · [Original candidates](49zzep-screen.csv) · [Direct hits, header only](49zzep-hits.csv) · [Attrition](49zzep-summary.csv) · [Population transfer](49zzeq-population.md)
