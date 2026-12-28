# 49zzdu · Which recurrent inputs remain active after withdrawal?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Apply the 49zzdp component algorithm to the final 500 ms of each 49zzdt recording. Use bp for selection, bs for transfer. Keep the positive fixed graph, excluding modified KC sources and self-edges. Require ≥7/8 active histories and ≥3/4 per initial reward, then iteratively retain nodes receiving ≥50% of total positive input from retained cells. Check previous aggregate counts. Require one nontrivial strongly connected component containing the four leading cells, with ≥50% within-component positive input for each in both cohorts and maintained activity under the same gates. Verify no stimulated olfactory or BPN roots remain. Quantify overlap with 49zzdp.

Rank individual positive incoming edges per leader on bp and report bs shares. Separately test a compact recurrent subset by repeating the peeling with 90% instead of 50% internal contribution, without changing the primary gate. If the primary component passes, plan a reversible interruption of only the four leaders' incoming drive from its members to test the dependence of ongoing PAM firing. Avoid treating observational membership as evidence of causal sufficiency. If the primary test fails, diagnose lost inputs first.

## Results

The primary component contained 1,620 cells, including all four leading cells and 1,480 members of the approach component. No stimulated olfactory or BPN root remained active in the final window. The same component supplied 96.39–99.92% of positive input to the four leaders across the two cohorts. The 90% pruning test left none of the four in a surviving component. That stricter test requires high support for all retained members, beyond the four leaders.

The largest bp / bs contributions to right and left CRE011 came from same-side SMP177 (32.74 / 32.97% and 35.91 / 35.90%). Right SMP177's top input was M_spPN4t9 (10.74 / 11.13%). Left SMP177's was LAL115 (15.85 / 15.70%). These shares motivate a temporary interruption experiment. They do not prove causal influence.

Run `PYTHONPATH=src .venv/bin/python experiments/05_learning/49zzdu_latecore.py`. The [replay](49zzdu-replay.npz) retains the positive graph induced by roots active at least once in the 16 late windows. All dropped sources contributed zero to these windows. [Members](49zzdu-members.csv) · [Summary](49zzdu-summary.csv) · [Rankings](49zzdu-ranks.csv) · [Interruption](49zzdv-interrupt.md)
