# A20 · Reversible motor calibration

## Plan before analysis

Test an engineered optional decoder without altering spikes, walking, synaptic weights or the 100 ms body filter. It has no side label for odour, source position, preferred turn, fixed lateral offset or trial timer. On each 50 ms window use d = left minus right DNa02 spikes and q = 1/(1 + pooled antennal events per target / 0.1). Start m at zero. Output clip(0.4 × (d − q × m), ±1), then update m by q × (d − m)/10. If both DNa02 cells are silent, return zero. The ten-window time constant and sensory scale are engineering choices. Pooled sensory activity reduces compensation symmetrically since A16 showed directional recruitment in five biased pathways. A20 uses delivered antennal pulses as a proxy. Validate separately using emitted sensory spikes. The original controller stays the default.

Replay both A02 minutes, A01 rest, the A06 ten-second matched traces, and A10 intact left/right histories including their entire pre-odour prefix. No resets inside a history. Require absolute signed command sum reduced ≥80% on each air history after the first second, nonzero variation (standard deviation ≥0.1) on active histories, zero output at rest, and exact sign reversal when swapping DNa02 sides. In each A10 odour half require correct sign, ≥90% absolute sum retention per direction and ≥90% contrast retention on both seeds. Report all failures. Passing warrants fresh sensory histories and body replay. This only tests a downstream correction, not a neural explanation or evidence of natural behaviour.

## Results

All checks passed. After one second the signed command sum fell by 97.3% and 97.9% in A02 and 94.4% and 96.7% in A06. Standard deviations remained 0.56–0.62. Rest stayed silent and mirroring reversed commands exactly. A10 kept 99.6% and 100.2% of contrast, with ≥98.5% magnitude in every direction. A20 used delivered pulses. It does not show whether actual sensory spikes or a moving body will work.

[Measurements](phase2-a20-summary.csv)
