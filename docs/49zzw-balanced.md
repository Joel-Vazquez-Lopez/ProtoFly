# 49zzw · Balanced acquisition, omission and hidden switches

## Plan before schedule generation or simulation

Keep 49zzp unchanged except for scheduling and recording all neuron counts during the two 900 ms samples. Use eight independent zero-trace histories, four per initial odour. Assign two early (episode 7) and two late (episode 8) switches per odour. Randomize timing with default_rng(495000) permuting [7,7,8,8] separately for each odour. For each initial odour and each episode before the fork randomly permute all four combinations of DM1 location and first odour across the four histories. Draw a separate such permutation for each offset S through S+3. Use default_rng(495001) for these permutations. Thus acquisition, omission, return and each post-switch offset cover every combination once per initial odour. The variable-length final prefix is only partially balanced. Timing stays hidden. Use distinct neural seeds 495101 + 100 × history + zero-based episode. Commit the schedule before simulation.

Withhold sugar on episode 5. At S, copy the learned trace and run move and stay branches with identical paired seeds for four episodes each. Require exact pre-taste equivalence at S including whole-brain counts, trace, choices and paths, score replay within 1e-7, exact update replay and path audit. Minimum upright ≥0.8, ≥90% taste classifications correct including timeouts as errors, and all 16 fork taste outcomes correct. Require ≥20/24 acquisition contacts, ≥6/8 intended omissions, ≥6/8 immediate returns with ≥3/4 per initial odour, ≥6/8 correct final pre-switch contacts. For late paired success require both branches correct at ≥12/16 offsets +2 and +3, ≥6/8 per initial odour and at least one per history. Require all gates for overall pass. Report each history and errors by target, side and order. Primary DM1 comparison uses episodes 2–6 only, 20 per odour. Call a DM1 disadvantage replicated if DM1 has ≥3 more errors than DM4. Report signed margins and avoid treating episodes as independent replicates.

The downstream analysis will be specified separately before examining recordings. Native downstream cells are observed in parallel. The active controller decides at the right MBON reader and steers with receptor feedback, so downstream activity cannot by itself explain its choice.

## Reproduction

The controller is identical to [49zzp](49zzp-random.md). Timing, position and order are environmental variables. Only sensory stimulation uses layout and order. The reader compares the 15 right MBON outputs with their previously frozen coefficients. Reward first influences the brain at contact. Neither the route map nor reconstructed input strength directs a choice. The only memory carried across episodes is the engineered signed KC trace. The simulated animal still receives separate initial odour samples and a fixed steering rule during movement.

Use the local connectome and calibration arrays prepared for 49zzp. The [manifest](49zzw-schedule.csv) contains 84 distinct seeds. Before the fork 52 contacts are shared. There are also 64 branch episodes, forming 32 matched pairs. Two consecutive episodes in one history are repeated observations. They are not independent replicates. Each history has its own neural seeds, body reset and zero initial memory.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --balanced
done
.venv/bin/python "$D/49zzw_report.py"
.venv/bin/python "$D/49zzx_paths.py"
.venv/bin/python "$D/49zzw_plot.py"
.venv/bin/python "$D/49zzy_population.py"
.venv/bin/python "$D/49zzaa_late.py"
```

[Episode records](49zzw-results.csv) · [Pairs](49zzw-pairs.csv) · [History summary](49zzw-summary.csv) · [Every path](49zzw-traces.csv) · [Replay arrays](49zzw-replay.npz)

Episode numbers begin at one. Histories use zero-based indices in the files. Sugar gives the scheduled target (0 for DM1, 1 for DM4), even on episode 5 when both patches are empty. Target side is 0 for left and 1 for right. Target order is 0 for first and 1 for second. Margin is the target score minus the alternative. The trace and per-sample arrays are ordered by episode-table row. MBON order follows the [original reader](49zzb-model.csv), and route cells are indexed by the accompanying root IDs. The full-brain archives stay local. The compact public replay includes the counts used for each reported neural stage.

## Results

**The early DM1 disadvantage did not meet the replication threshold. The late comparison failed in one history.** DM1 scored 18/20 against DM4 at 20/20 during episodes 2–6. The difference was two errors, below the three required. Both misses occurred with DM1 presented first, one per side. These counts do not establish equivalence.

![Physical contacts in the eight histories and their paired branches](49zzw-contacts.png)

| Target | Left, first | Left, second | Right, first | Right, second |
|---|---:|---:|---:|---:|
| DM1 | 4/5 | 5/5 | 4/5 | 5/5 |
| DM4 | 5/5 | 5/5 | 5/5 | 5/5 |

| Gate | Result | Verdict |
|---|---|---|
| Acquisition | 23/24 | Pass |
| Empty patch | 8/8 | Pass |
| Immediate return | 7/8 (DM1 3/4, DM4 4/4) | Pass |
| Last episode before switch | 7/8 | Pass |
| Late pairs | 13/16, with 7/8 starting on DM1 and 6/8 starting on DM4 | Pass |
| At least one successful late pair per history | 7/8 histories | **Fail** |
| Taste | 115/116 overall, 16/16 at the fork | Pass |
| Physical and replay checks | Minimum upright 0.907, 116/116 chosen patches reached, exact pre-taste equivalence | Pass |

The sole taste error occurred in history 8 on episode 2. A rewarded DM4 contact produced 21 spikes. The original 30 threshold was retained. History 2 reached the newly rewarded DM1 on the first episode after the change, then reverted to DM4 on both late episodes. History 5 missed one late DM1 contact when sugar stayed in place. All three late errors involved DM1. The [paired analysis](49zzaa-late.md) tests how the two branches differed.

| History | Initial | Switch | First successful pair after switch | Late pairs | Wrong contacts before fork / move / stay |
|---|---|---:|---:|---:|---|
| 1 | DM1 | 8 | +2 | 2/2 | 1, 7 / 8, 9 / none |
| 2 | DM4 | 7 | +1 | 0/2 | none / 7, 9, 10 / none |
| 3 | DM1 | 8 | +1 | 2/2 | 1, 6 / none / 8 |
| 4 | DM4 | 8 | +1 | 2/2 | none / 8 / none |
| 5 | DM1 | 7 | +1 | 1/2 | none / none / 7, 10 |
| 6 | DM4 | 8 | +2 | 2/2 | none / 8, 9 / none |
| 7 | DM1 | 7 | +1 | 2/2 | 1, 3 / 7 / none |
| 8 | DM4 | 7 | +1 | 2/2 | 1 / 7 / none |

A fork-episode choice is made before the first different taste. It necessarily misses in one branch. The [measured pathways](49zzx-paths.md) and [trace-removal test](49zzz-reset.md) distinguish reward-dependent neural changes from raw preference.
