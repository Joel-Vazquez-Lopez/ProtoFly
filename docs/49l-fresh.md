# 49l · Does the steering difference repeat?

## Plan and pass criteria, written before running

Use 12 new paired test seeds 49101–49112, fixed in advance. For each, reset the intact 49j brain and compare A (KC → target MBON ×5) with B (same scale, same 113 hand-selected KC outputs set to zero) for DM1 and DM4, using identical sensory draws within pairs. Freeze 49j's mask, verify the saved node order and replay seed 49004 DM1 A and B against all saved neuron counts before starting. Exclude that check from analysis. No refitting, reward, body lesion or control C rerun. DM4 controls for odour specificity. The previous inactive-cell control was weak.

Count [100,1000) ms. Primary effect per seed is B minus A in DNa02 left minus right, with negative direction predicted from 49j. Require all of the following for replication, using hand-set diagnostic thresholds.

- DM1 mean ≤ −5 spikes (half the exploratory magnitude), negative on at least 10/12 seeds.
- Absolute DM4 mean <5 and DM1 change more negative than DM4 on at least 10/12 matched seeds. Ties count against the prediction.
- Upstream gate from 49h on pooled counts, DM1 target MBON loss ≥30% and absolute DM4 change <10%. Report this separately even if steering fails.

Report paired values, mean and 95% Student t intervals across seed differences, exact one-sided sign tails against probability 0.5 (ties treated as failures), side-specific means, walking totals and individual sides. Save 18 consecutive 50 ms windows and whole-brain counts locally. Treat failure as lack of replication at these criteria, not proof of no effect. If steering passes, check whether the signal survives the movement controller. If steering fails, test whether the same inputs can support reward-specific memory in held-out trials before more body work. This diagnostic cannot unlock experiment 50.

### Seed correction before any new paired result

The initial process was launched with 49101–49112. On reviewing 49 and 49d, I found 49101–2 were used for training there. Exclude both unconditionally and shift the entire fixed range to **49103–49114**. The first process may finish its original range, with only 49103–12 retained, then the corrected script resumes for 49113–14. No outcomes informed this correction. All other criteria stand.
