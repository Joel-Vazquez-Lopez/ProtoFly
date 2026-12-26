# 49ze · Does a direct MBON connection carry the effect?

## Plan before intervention

Run if at least one of the four direct targets passes 49zc. Pick the first passing direct target in the frozen discovery ranking. Test only its listed strongest direct edge. This tests neural transmission even if 49zd fails. If an action also passes 49zd, replay the intervention through the same gait for that endpoint. Do not infer behavioural mediation from neural effects alone.

Preserve paired draws, training, weights and all settings from 49zc through 300 ms. At the same boundary as the memory update, set the selected edge weight to zero for the remaining 700 ms. Run both reward assignments in all four conditions for all ten seeds (80 trials). Use intact 49zc trials as paired controls. Verify the edge endpoints, nonzero weight, identical KC prefixes and first four motor and candidate bins against intact trials. Do not assume the opposite reward response stays at the intact baseline after cutting the edge.

Primary quantity is the signed matched-minus-opposite contrast intact minus the same contrast cut. Orient by the discovery sign. Require loss of ≥50% of the intact mean contrast in each odour × source-side combination and positive loss in ≥9 of 10 seed averages (one-sided sign tail 11/1024 or smaller, ties against). Require that the matched-versus-opposite reduction in pooled target MBON spikes stays ≥30% for both odours under the cut. Report raw means under both assignments to identify floor or ceiling effects. These cutoffs are hand-set. Apply the same loss criteria separately to any passing action, oriented by its intact direction. A pass establishes dependence under this manipulation in these simulated trials only. The same seeds are deliberately reused for paired contrasts, so this is not independent replication. A failed gate does not rule out parallel inputs.

## Results · 26 December 2026

**The neural intervention passed.** The first qualifying direct target was left AL-MBDL1. At 300 ms we disabled only the modelled inhibitory connection from right MBON09 (720575940630864847) to AL-MBDL1 (720575940648669060), representing 87 contacts. All 80 cut trials matched intact prefixes and initial windows. All ten seed averages lost contrast. Target MBON reductions relative to opposite reward remained 51.56% for DM1 and 51.41% for DM4 with and without the cut. This comparator differs slightly from the baseline used for 49zc.

| Stimulus | Intact matched / opposite | Cut matched / opposite | Contrast before → after | Lost |
|---|---:|---:|---:|---:|
| DM1 L | 57.2 / 36.1 | 60.9 / 53.4 | 21.1 → 7.5 | 64.45% |
| DM1 R | 50.3 / 19.3 | 57.4 / 46.4 | 31.0 → 11.0 | 64.52% |
| DM4 L | 59.4 / 37.6 | 62.1 / 54.4 | 21.8 → 7.7 | 64.68% |
| DM4 R | 48.0 / 19.1 | 55.3 / 45.0 | 28.9 → 10.3 | 64.36% |

Removing inhibition raised firing in both assignments, especially under opposite reward. The remaining contrast shows this connection only partly explains the separation. The fraction lost describes the effect of this intervention in the recurrent model. It cannot be interpreted as a fraction of learned behaviour. [49zd](49zd-action.md) yielded no action for mediation testing, so there was no cut-body replay.

Run after 49zc to reproduce the [table](49ze-test.csv).

```sh
PYTHONPATH=src .venv/bin/python experiments/05_learning/49z_trials.py local_DM1,local_DM4 --downstream --cut
.venv/bin/python experiments/05_learning/49ze_edge.py
```
