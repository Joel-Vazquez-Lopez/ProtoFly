# 49z · Can the same KC carry a different effect in different contexts?

## Plan and gates before running

[49y](49y-overlap.md) found that shared Kenyon cells (KCs) supplied most of the intended loss and over 98% of direct interference. A constant gain on a KC changes both responses whenever it fires. Test a conditional gain at each mushroom body output neuron (MBON). Each target can use only its own existing nonzero KC afferents. Preserve the anatomical connectivity and reward history. Do not select KCs by odour, give the rule odour or side labels at test, or use future spikes.

### Fixed experiment

Use the [49w](49w-repeat.md) movement configuration with new paired seeds 49901–12. Record both odours on both sides. Retain the 50/10 Hz common and 100/20 Hz identity stimulus, 50 Hz BPN drive, four disabled DNge054 → DNg100 connections and ×5 KC → target scale. Count 100–1000 ms, with a 100–300 ms observation interval followed by 300–1000 ms expression. Verify the baseline setup against both odours on seed 49804 and both sides using every saved KC count and motor window. Stop on any mismatch.

Train on 49901–6 (12 pairs ordered by seed then left/right), freeze and evaluate on 49907–12. Each pair presents both odours, with a directly supplied reward bit. Test DM1 rewarded, DM4 rewarded and a balanced schedule reversing the assignment each seed (DM1 rewarded on odd training seeds). Test all 924 six-of-twelve balanced assignments in the input analysis. Exclude no cells or seeds based on outcome. Count side pairs as dependent.

### Hand-set rule

For each MBON use the vector of square roots of its presynaptic KC counts in the observation interval. Normalise each vector to unit Euclidean length (silence stays zero). Learn the mean vector for rewarded observations and the mean for omissions. A target enables memory only if both classes have nonzero means and the nearer mean correctly classifies every training observation in leave-one-seed-out validation. Each fold excludes both sides and both odours for one seed. Ties fail. Refit means on all training observations. On a new trial activate only if the observation is nonzero and strictly nearer the reward mean. Reduce existing weights from previously reward-active KCs at that target by 80% for the following 700 ms. Define reward-active as at least one spike in the full scored interval of any rewarded training trial. No weight reaches zero.

This is an engineered local pattern detector with trial timing, stored training examples for validation, fixed strength and direct reward. It is not a measured biological mechanism. No extra motor commands or new network edges. The rule must earn a comparison against the same split's [49x](49x-expression.md) unconditional count update (normalise by total counts plus one and use gain 3, unchanged over the full 900 ms).

### Primary gates

1. **Input accounting.** Use saved baseline spike counts × absolute target synapse counts, pooled over seeds and sides for each odour. Conditional reductions apply to the late interval only. Define shared KCs for analysis by nonzero training activity for both odours. For each assignment require at least 100% of the comparator's rewarded shared-cell loss, at least as much total rewarded loss, at most half the absolute unrewarded loss and <5% total unrewarded loss. Require a larger rewarded than unrewarded fractional loss on both sides and all 12 held-out pairs. Require each balanced schedule to change either odour by <10%. Report all failures.
2. **Brian2.** If the input test passes, express the rule in the brain and rerun the count comparator on the same held-out pairs. Use the actual prefix from each simulation and verify it against baseline before changing weights. For both assignments require rewarded MBON drop ≥30%, absolute unrewarded change <10%, lower rewarded spikes on ≥10/12 pairs, at least as much rewarded reduction as the comparator and at most half its absolute unrewarded change. Require <10% absolute changes in both balanced-control responses. Report matched effects by side, walking and steering. The 900 ms denominator stays fixed. An input pass alone is insufficient.
3. **Contribution check.** If the brain gate passes, replay the conditional rule with shared inputs protected from depression (analysis-only ablation using training labels). Require a smaller rewarded spike reduction by ≥5 percentage points in each assignment to conclude shared changes contributed materially in the model. An ablation does not define the learning rule.

If a gate fails, isolate its cause before any new design. Do not tune on test seeds. Even a pass is a controlled memory demonstration, not learned navigation. Keep experiment 50 on hold pending movement and learning integration.

## Input result · 26 December 2026

**Passed in both reward directions.** All four reference conditions reproduced the 49w KC counts and every 50 ms motor window. The 12 new seeds produced 48 baseline recordings. The training half contained 415 shared KCs. The model contained 15,535 nonzero KC → target connections.

Shares below use the full baseline input for the indicated odour as denominator. The shared columns are contributions to those totals. These are spike-weight products, not changes in MBON spikes.

| Reward | Rule | Rewarded loss | From shared KCs | Unrewarded loss | From shared KCs |
|---|---|---:|---:|---:|---:|
| DM1 | 49x counts | 21.352% | 17.440% | 8.698% | 8.637% |
| DM1 | 49z local | 59.401% | 56.774% | 0.082% | 0.082% |
| DM4 | 49x counts | 16.366% | 10.427% | 3.005% | 2.941% |
| DM4 | 49z local | 58.699% | 54.997% | 0.000% | 0.000% |

Seventeen of the 30 MBONs qualified in each assignment. Of 204 possible target activations per odour (17 targets × 12 tests), DM1 reward activated the rule 204 times for DM1 and three times for DM4. DM4 reward activated it 201 times for DM4 and zero times for DM1. All 924 balanced schedules produced zero estimated loss for both odours. The strict training validation can disable a target entirely under inconsistent reward, so a zero control is partly a property of the decision rule.

| Held-out seed | DM1 reward gap L / R (points) | DM4 reward gap L / R (points) |
|---|---:|---:|
| 49907 | 56.00 / 61.05 | 59.01 / 59.04 |
| 49908 | 58.14 / 61.41 | 56.99 / 59.25 |
| 49909 | 57.34 / 61.19 | 57.10 / 59.98 |
| 49910 | 57.85 / 60.99 | 55.69 / 60.70 |
| 49911 | 57.70 / 60.43 | 57.77 / 60.01 |
| 49912 | 58.35 / 60.66 | 57.82 / 60.43 |

The [body check](49z-body.md) has its own criteria. All 49z results are for hand-set trial times, an artificial reward bit and one fixed model.
