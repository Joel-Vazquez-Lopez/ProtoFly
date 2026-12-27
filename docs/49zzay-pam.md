# 49zzay · Does the released taste response reach left PAM08 below threshold?

## Plan before paired recording

Measure left PAM08 …028 (720575940610569028) at 0.1 ms resolution after integration and before thresholding. Reproduce the eight original sugar contacts and the same eight sugar contacts under the exact 49zzax diagnostic. Use identical seeds and pre-contact states. Require exact original physical paths within 1e-7, original whole-brain sniff counts and exact first 100 ms and last 900 ms whole-brain spike counts versus the corresponding 49zzah and 49zzax records. Verify the actual model weight and delay of the CB0114 → PAM08 connection. Require identical pre-arrival PAM08 voltage and zero target spikes throughout for linear analysis.

For each trial report mean voltage, peak and closest gap over the 1000 ms contact, and the change in mean voltage. Sum the predicted linear voltage contribution of CB0114 spikes at their recorded times using the same filter as 49zzav. Compare to the measured shift, reporting the residual from other inputs. Check the first affected integration step after the first arrival against the direct prediction to 1e-6 mV. Do not interpret post-arrival changes as direct alone. Call the direct signal verified if all eight first steps match and are positive. Call a sustained shift if the full-window mean rises by ≥0.1 mV on average, with ≥7/8 positive and ≥3/4 per initial assignment. Call it far below firing if all intervention peaks remain at least 1 mV short. These are matched circuit diagnostics, not learned behaviour.

## Results

All eight original and eight intervention replays matched their reference recordings. The measured connection adds 1.65 mV to the synaptic state g after 1.8 ms. The first voltage change, 0.008148 mV at the next integration step, matched the prediction within 1e-6 mV on every pair. No earlier divergence was detected.

Mean voltage rose in 8/8 pairs by 0.021166 mV on average. Direct events predicted +0.019420 mV, leaving a +0.001746 mV average residual. The sustained shift failed the 0.1 mV threshold. PAM08 remained silent, with the closest intervention peak 6.726 mV below threshold. The signal reached this particular target electrically only under the diagnostic intervention. This does not show reward-driven learning.

[Voltages](49zzay-voltage.csv) · [CB0114 events](49zzay-events.csv). Run the [49zzah worker commands](49zzah-reward.md) with `--pam-probe`, then `.venv/bin/python experiments/05_learning/49zzay_pam.py`.
