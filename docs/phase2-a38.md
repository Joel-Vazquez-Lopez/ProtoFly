# A38 · Physical stop and restart on fresh histories

## Plan before simulation

Replay all four A37 traces in the A03 body, with unchanged A12 forward rule, frozen A24 decoder, measured pooled sensory spikes, average of the two prior A23 trims when walking, and original filter. No change to gait, no reset, no odour source or environmental feedback. Check clocks within 1e-7 s, filter within 1e-8, posture ≥0.8, and finite states. Compare path length and displacement over the last 0.5 s before final offset and each second after it. Require a commanded stop throughout the last 0.5 s before offset with ≤1 mm path, restart within one second, ≥16 walking windows in final air, ≥5 mm final-second path and ≥5 mm more final path than matched control. Report motion even when a test fails. This tests the execution of the recorded command, not navigation.
