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
