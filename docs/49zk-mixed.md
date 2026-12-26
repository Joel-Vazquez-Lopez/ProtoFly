# 49zk · Mixed-intensity readout

## Plan before fitting and fresh simulation

The direct score failed at half strength. Preserve the 49zh side model and memory mechanism. Change only the engineering match classifier. Train ridge as in 49zh on both assignments from 49z test, 49zc and 49za, using the four direct cells plus the 30 target MBONs to capture the upstream response. Do not feed intensity or stimulus labels at inference. This expands the bypass to include the memory population. Both training composition and features change, so the test cannot isolate which matters.

Lock coefficients first. Test fresh half-strength seeds 490401–410 under all three conditions. Repeat the exact 49zh neural and 49zi physical and distance gates, including the prefix and pooled memory checks. Report failed gates and withhold physical replay if the neural criteria fail. Also assess full-strength 49zh observations as a regression check only. They were excluded from fitting but earlier results are known. Do not replace the validated full-strength controller on this evidence.

## Reproduction

The readout uses 176 training observations. The side weights are inherited from 49zh. The held-out 49zh regression check does not supply training data.

```sh
.venv/bin/python experiments/05_learning/49zk_mixed.py
git diff --exit-code docs/49zk-weights.csv
PYTHONPATH=src .venv/bin/python experiments/05_learning/49z_trials.py baseline,local_DM1,local_DM4 --downstream --mixed
PYTHONPATH=src .venv/bin/python experiments/05_learning/49zk_mixed.py --validate
```

Only after a qualifying export, run the two 49zi body commands with the extra flag `--mixed`.

## Results · 26 December 2026

**The mixed readout and delayed action passed on fresh half-strength trials.** All prefix and early motor checks passed. Under DM1 reward the DM1 target response fell 46.94% and DM4 fell 3.71%. Under DM4 reward DM4 fell 44.92% and DM1 was unchanged. Each matched response fell on 20/20 trials.

The [mixed classifier](49zk-scores.csv) classified 80/80 assignment trials and 40/40 baselines correctly. Every pair switched and every seed average increased. The unchanged side readout scored 79/80 and 39/40. Both mistakes were left-source DM4, under opposite reward and baseline respectively. In the [full-strength regression check](49zk-full-scores.csv), both readouts classified all 120 observations correctly and all 40 pairs switched correctly. The earlier failed four-cell transfer remains a separate result.

| Stimulus | Matched / opposite yaw (rad) | Yaw gain (rad) | Matched / opposite progress (mm) | Progress gain (mm) |
|---|---:|---:|---:|---:|
| DM1 L | 2.053 / 0.134 | 1.919 | 10.191 / −2.318 | 12.509 |
| DM1 R | 1.625 / 0.616 | 1.010 | 2.542 / −7.265 | 9.806 |
| DM4 L | 2.053 / 0.040 | 2.013 | 10.191 / −2.649 | 12.839 |
| DM4 R | 1.623 / 0.616 | 1.007 | 2.537 / −7.265 | 9.802 |

[Body records](49zk-body.csv) cover 240 observations with ten unique gait inputs. Across both endpoints all 40 pairs improved and all ten seed averages were positive. Matched steering was correct on 40/40 trials, baseline and opposite on 39/40 each. Baseline mean yaw in DM1 L/R and DM4 L/R order was 0.134, 0.616, 0.059 and 0.616 rad. Minimum mean path was 11.60 mm and minimum upright score was 0.926. The largest blind differences occurred on left DM4 at 0.0943 rad and 0.331 mm. The yaw control narrowly cleared the 0.10 rad limit. Rightward progress remained much lower than leftward progress.

This result includes supervised access to the MBON population. The original memory detector, sampled stimulus, delayed action, fixed steering gains and virtual evaluation geometry remain engineering assumptions. The two intensities use different validation cohorts. No experiment here establishes self-directed choice, learned steering through the native motor pathway, or online reversal.
