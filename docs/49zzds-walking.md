# 49zzds · Does ongoing artificial walking drive maintain PAM input activity?

## Plan before recording

Use the same 16 original withdrawal approaches. At contact turn off the 50 Hz BPN Poisson source in addition to taste and olfaction. Run once with original zero sensory refractory periods and once with the 49zzdr sensory restoration. Keep BPN refractory settings unchanged to isolate removal of the drive. The 49zzdq off arm and 49zzdr are the corresponding walking-drive-on controls. Match all approaches, final pre-contact events, poses and seeds. Check the BPN group identity and rates, exact zero refractory sets, and all external Poisson rates after contact. Record one second without learning.

Apply the same per-source baseline persistence criteria as 49zzdr. For each of the four leading cells call dependence on walking drive if the corresponding drive-on arm passes baseline persistence and drive-off final 500 ms counts fall below half the drive-on counts in ≥7/8 histories with ≥3/4 per initial reward separately in both cohorts. Report both sensory settings separately. Report active PAM, BPN, olfactory, component, detector and whole-brain counts, including the last spike time where available. If withdrawal eliminates activity, trace the BPN input route. If all four sources persist without external Poisson drive, test whether restoring BPN refractory settings changes this and compare to unstimulated initialization. No claim about an intact fly.

## Results

All approaches, poses, settings and rate checks passed. No walking-drive-off trial reproduced every spike of the original walking-drive-on trial. All four leading cells passed persistence in every history with both sensory settings. In neither condition did any of the four fall below half of its matching drive-on count. BPN and olfactory target counts reached zero in the final 500 ms of each walking-drive-off trial. CB0573 remained silent.

| Group | bp original sensory / restored | bs original sensory / restored |
|---|---:|---:|
| Four leaders | 1,808 / 1,782 | 1,837 / 1,855 |
| Eight PAM targets | 330 / 313 | 328 / 331 |
| Approach component | 271,769 / 271,634 | 282,518 / 284,060 |
| Whole brain | 648,500 / 648,500 | 684,384 / 688,772 |

The columns give final half-second spike totals over eight histories with all five Poisson groups off. With sensory refractory periods restored, the four leaders retained 88.04% and 91.51% of pre-contact totals. This establishes persistence over one second after stimulation. The walking cells still had zero refractory periods.

Run both 49zzdq cohorts with `--odour-drive no-walk` and `--odour-drive no-walk-restored`. Then run `PYTHONPATH=src .venv/bin/python experiments/05_learning/49zzdr_refractory.py`. In the joint archive, off is the historical 49zzdq withdrawal control with BPN stimulation retained, restored is 49zzdr, and the two no-walk arms are 49zzds. The off control's BPN settings are from the original setup. New arms include explicit live checks. Last ticks are in 0.1 ms units with −1 for silence.

[Controls](49zzds-controls.csv) · [Bins and last spikes](49zzds-bins.csv) · [Summary](49zzds-summary.csv) · [Extended withdrawal](49zzdt-cold.md)
