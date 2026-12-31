# A58 · Diagnose the overturn and late steering errors

## Plan before analysis or simulation

Use the complete A57 panel with no new training. Separate loss of balance in A56 seed 657014 from the early-to-late comparison. Reproduce the original and A55 walking control at 50 ms resolution to 1e−7. For the A56 fall record thorax orientation, height, walking, turn, gait phase, maximum commanded joint change and number of commanded adhesive feet every 1 ms around the first sampled up <0.8. Report first up <0.8 and <0, and timing relative to starts, stops and steering resets. Commanded adhesion does not measure contact force.

### Matched mechanics tests

Identify all A56-only walking windows up to the first sampled instability. From the same warmup individually revert each such window to the A55 value, leaving every other window and steering command intact. Also revert all such windows through instability together. Test separate controls beginning 250 ms before the first unstable sample (bounded by start) and lasting through the trial. Suppress turn resets only, set steering target to zero without resetting the stored turn, hold the last actuator pose while stopped with adhesion on, or keep walking continuously. Keep all other inputs fixed. Verify identical prefixes to 1e−7. Require finite poses and report both minimum up and end up. Call a change stabilizing only if up stays ≥0.8 through the full run at 50 ms sampling. Distinguish prevention of inversion (no negative up) from stability. A successful single-window substitution identifies sensitivity to timing in this deterministic replay, not a unique physical cause. If no single change works, report that. No controller promotion.

### Longer sequences

Use first and last three reversals per history and rule (48 per period), no lag correction. Reproduce all A57 yaw signs. Report all histories and the matched subset excluding either rule's known upright failures (657008 and 657014). Count errors by first failed sign among raw clipped DNa02 target, target restricted to walking windows, actual filtered steering during walking and physical yaw. Classify no walking separately before sign tests. Report walking fraction, forward spikes per second, reset delay, direction mix and paired history gains/losses. Flag a stage as a major contributor only for an increase of ≥3 misses and ≥half of the net increase for A56. Use the same rule for the stable subset. Sign accounting is descriptive.

For A56 replay each of the 96 selected epochs from a newly warmed body with gait time zero. Preserve the exact recorded walking stream, steering filter state at epoch start, resets and targets. Compare yaw sign on the same interval and report instability. Call prior mechanical state a substantial contributor only if this reduces the early-to-late error gap by ≥50%, rescues ≥half the original late misses, and strictly improves late accuracy. Report gains and losses and stable-subset results. This intervention changes both gait phase and body pose. It cannot isolate neural fatigue from differing inputs. Two low-priority workers maximum. Publish all results, including failed controls. No follow-up.

## Results

**The overturn depended on the precise timing of a short walking burst during a steering change.** Late steering errors also increased in histories where the fly stayed upright. Motion timing and the body's response both contributed.

![Measured loss of balance and early versus late steering errors](phase2-a58-diagnosis.png)

### Fall in seed 657014

Two consecutive 50 ms windows each contained two DNg100 spikes. This qualified for the A56 start but fell below A55's four-spike threshold. Walking began at 1.550 s. At 1.600 s, halfway through the gait cycle, the steering filter cleared a rightward value of −0.834. The largest commanded joint change within the next millisecond was 0.677 rad. Two successive zero-count windows ended walking at 1.650 s. All six adhesion commands were then on. The thorax kept rising and tilting. The upright component fell below 0.8 at 1.681 s and crossed below zero at 1.719 s, 69 ms after stopping. The body remained inverted at 12 s.

| Matched replay | Minimum up at 50 ms samples | Stable throughout |
|---|---:|---|
| A56 reproduction | −0.979 | No |
| A55 reproduction | 0.902 | Yes |
| Omit first 50 ms of burst | 0.910 | Yes |
| Omit second 50 ms | 0.908 | Yes |
| Omit both | 0.904 | Yes |
| Disable resets from 1.450 s | −0.969 | No |
| Zero steering target from 1.450 s | 0.924 | Yes |
| Hold last joint pose while stopped from 1.450 s | −0.991 | No |
| Walk continuously from 1.450 s | 0.909 | Yes |

The two failed interventions first sampled negative at the same time as A56. The steering jump alone is insufficient to explain the fall because removing resets did not rescue it. Zeroing the steering target and continuous walking changed the approach to the burst as well as the event itself. These are sensitivity tests in one history. They cannot establish an individual foot slip, contact force or universal failure mechanism.

### Why later steering was worse

All 135 original reversals per rule reproduced. Comparing equal numbers of early and late reversals, A56 accuracy declined from 40/48 to 32/48. Ten histories worsened, two improved and four tied. A55 also declined from 42/48 to 36/48 (seven worse, two better, seven tied). On the 14 histories without either upright failure, A56 declined from 37/42 to 31/42. The fall cannot account for the whole gap.

| First failed stage on A56 misses | Early | Late | Early stable subset | Late stable subset |
|---|---:|---:|---:|---:|
| No walking during cue | 0 | 0 | 0 | 0 |
| Full-epoch raw target | 3 | 0 | 3 | 0 |
| Raw target during walking | 0 | 7 | 0 | 4 |
| Filtered turn during walking | 0 | 0 | 0 | 0 |
| Body yaw despite correct filtered sign during walking | 5 | 9 | 2 | 7 |

The walking-target and body categories met the major-contributor thresholds in both panels. Six late raw walking targets pointed the wrong way and one summed to zero. This first-failure accounting does not prove a specific cause in each trial. The seven cases had correct aggregate direction over the full cue. On average, walking occupied 70.1% of early and 64.5% of late windows per reversal. Forward activity was similar (43.0 versus 42.5 spikes/s) and mean reset delay fell from 14.6 to 8.3 ms. The left cue count changed from 23 to 24 of 48.

### What changes with a fresh body?

Each isolated replay started with the same incoming steering state and motor commands but a warmed body and gait time zero. All 96 stayed upright. Early misses fell from eight to six (five rescued, three lost) and late misses fell from sixteen to ten (nine rescued, three lost). The early-to-late gap halved from eight misses to four, meeting all three criteria for sensitivity to prior mechanical state.

On the stable subset the gap only shrank from six to five. Early misses fell from five to four and late misses from eleven to nine. Only five of eleven late misses were rescued and three previously correct late turns were lost. This failed the prespecified test. The results support an effect of prior body state on the full panel, with weaker evidence among the stable histories. They do not establish neural fatigue. The sensory histories and cue durations also vary. No controller was changed.

### Verification and reproduction

Nine full-body replays and 96 isolated replays completed. Both baselines matched A57. Prefix, filter, pose and timing checks passed. Three tests passed across stability_checks.py and noisy_checks.py. From the repository root with PYTHONPATH=src run experiments/06_autonomy/stability.py with .venv-body/bin/python once with argument 0 and once with 1. Existing outputs are skipped. Use .venv/bin/python for stability_report.py, stability_figure.py and pytest on stability_checks.py.

[Fall controls](phase2-a58-controls.csv) · [A56 millisecond trace](phase2-a58-a56-detail.csv) · [A55 millisecond trace](phase2-a58-a55-detail.csv) · [Epochs](phase2-a58-epochs.csv) · [Comparison](phase2-a58-comparison.csv) · [Paired histories](phase2-a58-paired.csv) · [Criteria](phase2-a58-criteria.csv) · [Poses](phase2-a58-body.npz)
