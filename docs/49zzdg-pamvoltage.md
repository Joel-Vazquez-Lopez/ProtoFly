# 49zzdg · Is the CL129 contrast visible in PAM08 voltage?

## Plan before analysis

Use the original 49zzbp and 49zzbs late PAM voltage archives. Freeze all five 49zzdf endpoints, with primary roots 720575940604479590, 720575940619299054 and 720575940623398524 selected by replicated negative total input. Analyze the other two as diagnostics. Verify ordered root identity, window shape of 900 samples at 1 ms after group integration, exact spike counts against both public archives and threshold. Do not infer exact peak between samples.

For each endpoint report mean voltage, sampled peak and threshold gaps separately for LB3c and LB3d. A reproducible negative voltage response requires mean LB3c minus LB3d ≤−0.1 mV and strictly negative differences in ≥7/8 histories with ≥3/4 per initial reward in each cohort. Also require an LB3d sampled peak within 1 mV of threshold in ≥6/8 histories per cohort to flag proximity to recruitment. Report all criteria independently. No claim about dopamine release from subthreshold differences. If all remain far below threshold, deprioritize these silent endpoints and focus on timing in PAM cells with existing spiking.

## Results

One primary target, right PAM08 root 720575940623398524, passed the voltage criterion. Its mean LB3c minus LB3d difference was −0.120 mV in bp and −0.147 mV in bs. Each had seven negative pairs out of eight, four even and three odd. The closest sampled LB3d peak remained 5.525 and 5.449 mV below threshold respectively. The other four cells failed response magnitude. No endpoint approached within 1 mV in either cohort. All five were silent. This is a small subthreshold decrease, with no evidence of dopamine release or learned reinforcement from this route.

[Full results](49zzdg-results.csv) · [Voltages](49zzdg-replay.npz). The array order is cohort (bp, bs), panel (LB3c, LB3d), history 0–7, ascending root and sample 0–899. Run `.venv/bin/python experiments/05_learning/49zzdg_pamvoltage.py` with the original subtype archives. The next priority is timing in PAM cells that already spike.
