# A53 · Locate the four missed right turns

## Plan before analysis or simulation

Use all 16 original-gate A52 histories. The four known misses were A39 639003 and A42 639001, 639002 and 639006. Keep the original 500 ms right-high epoch and negative yaw criterion, no lag correction. For both strong directions measure signed DNa02 spike difference, clipped target, target in walking windows, actual filtered turn averaged over all integration steps and over walking steps, initial filter state and body yaw. Check against A52 and report the first stage losing the requested sign, allowing later recovery. A sign mismatch alone is descriptive.

Replay to the end of the right epoch from the same warmup, commands and gait. For all 16 test two isolated interventions beginning exactly at right onset. (1) Zero the inherited turn state once, retaining the 100 ms filter. (2) Bypass filtering for the right epoch and use the raw clipped target. For the four misses also test zero steering and constant full right (−1), both unfiltered, during that epoch. These are diagnostic counterfactuals only. Leave walking and the entire prefix unchanged. Require all prefix poses and turns to match A52 within 1e−7, correct time and turn, finite poses and minimum sampled upright ≥0.8. Use at most two low-priority workers.

A rescue requires negative yaw in that same half second. Report margins and separately count turns reaching −0.05 rad or stronger. Call inherited state a sufficient explanation in a given replay if reset alone rescues it. If only bypass rescues it, implicate smoothing within the cue. If neither rescues but full right succeeds, diagnose inadequate command strength or timing relative to mechanics. If full right fails, flag a body or walking limitation. Compare neutral yaw to detect residual drift. Require ≥3/4 rescues for a common explanation and ≥11/12 preserved right turns for a broadly consistent intervention. No default changes or follow-up experiment.

## Results

**Inherited leftward steering was sufficient to explain three misses in these matched replays.** Resetting only the initial filter state rescued 3/4 and preserved 12/12 other correct right turns. All 15 reached at least 0.05 rad rightward. Both preregistered thresholds passed. Removing filtering throughout the right cue rescued only 2/4 and reversed one previously correct turn (A42 639004, +0.018 rad). Eleven of the other twelve remained correct and reached the margin. Original steering reached that margin in 11/12 previously correct runs.

### Four right-turn failures

Yaw changes in radians over the same half second. Negative is right. The first column identifies the sequence and seed.

| History | Original | Reset | Bypass | Neutral | Full right |
|---|---:|---:|---:|---:|---:|
| A39 639003 | +0.041 | −0.182 | −0.372 | −0.636 | −0.693 |
| A42 639001 | +0.316 | +0.137 | +0.310 | −0.188 | −0.159 |
| A42 639002 | +0.006 | −0.085 | −0.134 | −0.723 | −0.927 |
| A42 639006 | +0.321 | −0.322 | +0.056 | −0.309 | −0.238 |

In A39 639003 and A42 639002 the fly walked all ten windows. The raw mean steering targets pointed right (−0.24 and −0.34), but the filter began at +0.588 and +0.993 following left cues. Mean filtered commands were slightly left (+0.032 and +0.037).

In A42 639006 the filter began at +0.981. Its full-epoch mean pointed right (−0.359), yet the mean over the four walking windows was +0.330. Resetting the inherited state worked here while bypassing the filter did not.

A42 639001 had the right cue first. Its full-epoch target barely pointed right (−0.02). During the four walking windows the raw target averaged +0.95 and the filtered command +0.893. The sign was already wrong during movement before smoothing. Neither filter intervention rescued it. This supports a mismatch between steering and walking timing. It does not identify a particular upstream circuit.

All four neutral replays turned right, as did full-right replays. Thus body state and gait alone contributed rightward drift. In two cases neutral went farther right than full right. Resetting the filter changed the outcome under matched histories, but a negative yaw alone cannot establish active odour tracking. The reset used known cue onset and was tested only for right cues. It is not an autonomous controller. No defaults were changed.

### Verification

All 40 interventions matched their original prefixes and passed time, filter, finite-pose and sampled upright checks. The independent stepwise filter integration and wrapped yaw recount passed. Three tests passed across right_checks.py and gait_checks.py. For reproduction use PYTHONPATH=src and run experiments/06_autonomy/right_replay.py with .venv-body/bin/python once per seed 639001–639008, then right_report.py using .venv/bin/python. Existing replay CSVs are skipped. The tests use archived poses.

[Signal stages for both directions](phase2-a53-stages.csv) · [Paired turn angles](phase2-a53-turns.csv) · [Rescue counts](phase2-a53-counts.csv) · [Body poses](phase2-a53-body.npz)
