# 49x · Does count-based memory change output spikes during walking drive?

## Conditional plan before running

If the [49w](49w-repeat.md) count rule and neural steering gates pass, test the count update in the movement-configured Brian2 brain. Regardless of physical replay results this is a spike test only. Keep the 49w mixture, diagnostic four-edge removal, ×5 KC scale, 50 Hz BPN drive, direct reward signal, spike-count rule, 100–1000 ms window and paired seeds fixed. No parameter tuning.

Train on the 49w baseline KC recordings for 49801–3, both source sides, assigning reward to DM1, DM4 or the alternating control. Express the learned factors only after training. Rerun baseline and the three frozen weight conditions on 49804–6, both sides and both odours. Require every baseline KC count and every 50 ms motor count to reproduce 49w before interpreting. The same test records were used to assess the proxy. This tests transfer from a proxy to simulated output on a fixed split, not independent generalisation.

Use 49n's output criteria. Each assignment must reduce pooled rewarded target spikes by ≥30%, change unrewarded spikes by <10% in absolute magnitude and reduce rewarded responses on ≥5/6 pairs. Require both control changes below 10%. Report per-side target means, DNa02 L−R and total DNg100. Report how often the matched assignment yields fewer MBON spikes than the opposite assignment. No learned approach or body test is implied. Three independent test seeds limit inference. The alternating control is correlated with side as in 49r.

If this fails, retain the original thresholds and separate the unresolved memory problem from the steering demonstration. Do not select another gain on these test seeds.
