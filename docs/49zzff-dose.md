# 49zzff · Can a shorter taste signal tolerate weaker or partial stimulation?

## Plan before recording

Repeat each co and cs fork approach once. Verify the archived trace, sniff observations, score, choice, pre-contact path and odour context as in 49zzfc. Save the network at contact and restore it for each arm. First reproduce the archived 49zzfa full LB3c contact exactly, including its whole-brain spike train, with restored random state. Then reseed contact input only with 509101 + history in co and 509201 + history in cs. Use the same seed across arms within history. Do not replace any seed. Check against existing seed columns before recording.

For each panel apply the full 12 streams at 100 Hz, full 12 at 50 Hz, or just alternating indices A (0,2,…,10) or B (1,3,…,11) at 100 Hz. In partial arms keep the full-panel receptor configuration and set the unused stream rates to zero. This isolates stream drive from changes to the refractory configuration. Also record one no-taste control per history. Require matched receptor totals for each panel pair, active selected roots, zero inactive stimulus rates and correct drive totals. Report actual early and late sensory counts, inactive responses and any integrity failures. Require the average observed total for each reduced arm within 10% of half the matching full arm per cohort.

Freeze the 49zzfd left CB0480 100 ms rule (≥5 spikes). As prespecified duration controls use its unchanged 250, 500 and 1,000 ms thresholds (≥13, ≥26, ≥51 spikes) and the existing late bilateral CB0573 rule (≥2 each at 100–1000 ms). Require ≥7/8 correct and ≥3/4 per initial reward for every panel and stimulation arm in each cohort, including ≥7/8 correct rejections for omissions. Report all arm failures. No fitting. Compare these fixed rules descriptively on the same histories. A short-window failure with longer-window success implicates integration time. A failure at all durations warrants checking input scaling and anatomical routes before choosing another rule. No behavioral adoption.

## Results

All 16 archived full-panel controls reproduced the exact LB3c spike train. The 144 reseeded arms met the input checks. Each reduced condition delivered 49.3–50.7% of the full mean receptor count, with matched panel totals and zero inactive receptor spikes. These are new contact seeds on existing approaches.

| Frozen rule | Full | Half rate | Subset A | Subset B | LB3d positives | Omission positives |
|---|---:|---:|---:|---:|---:|---:|
| CB0480 100 ms | 16/16 | 10/16 | 16/16 | 9/16 | 0/64 | 0/16 |
| CB0480 250 ms | 16/16 | 14/16 | 16/16 | 6/16 | 0/64 | 0/16 |
| CB0480 500 ms | 16/16 | 16/16 | 16/16 | 8/16 | 0/64 | 0/16 |
| CB0480 1,000 ms | 16/16 | 16/16 | 16/16 | 8/16 | 0/64 | 0/16 |
| Bilateral CB0573 late | 16/16 | 16/16 | 16/16 | 15/16 | 0/64 | 0/16 |

Only the existing two-spike CB0573 criterion passed every gate. Longer integration recovered the rate reduction but did not solve subset B. The fast single-cell rule remains unsuitable for deployment across these stimuli. [Receptor routing](49zzfg-routing.md) tests the anatomical imbalance.

The initial parallel launch ended early with only cs history 0 verified. A serial retry exited with status 134 before saving co history 0. No specific cause was established. The final serial run copied the spike indices, restored the random state for the archived verification only, and explicitly seeded all test arms as planned. It completed the 15 missing histories. The retained cs history had the same explicit seed and checks. No failed seed was substituted. Full simulator state was restored in every arm.

Run 49zv_taste.py block zero with `--dose-events --fresh-events` and then `--dose-events --two-spike-events`. Run 49zzff_dose.py to score. [Seeds](49zzff-seeds.csv) · [Replay](49zzff-replay.npz) · [Trials](49zzff-trials.csv) · [All gates](49zzff-summary.csv)
