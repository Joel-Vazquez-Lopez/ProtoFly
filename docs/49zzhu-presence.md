# 49zzhu · Is missing taste distinguishable from the negative panel?

## Plan before analysis

Use 49zzff and 49zzho archived counts, 16 approaches each with nine matched contact conditions on two seed sets. Pool the same 24 sensory receptor roots across both panels without using their label. Freeze a simple presence criterion of at least one emitted spike in the contact second. Test it alone for presence, and combine it with the unchanged 49zzho three-cell reward detector. For an encountered patch classify reward first at >60, then negative taste if there is any receptor activity, otherwise missing evidence. No use of commanded drive, scheduled arm, chosen odour or ground truth in prediction.

Require all 256 stimulated contacts detected, zero false alarms across 32 omissions and perfect three-way classification on all 144 fresh 49zzho contacts. Check per-arm minimum and maximum, reject a gate that fails either seed set, and report activity on unstimulated receptors. These recordings share approaches. If it passes and 49zzht supports a neutral rule, prospectively test new histories with a sensory-only neutral update. No change to native PAM dynamics.

## Results · complete separation in the simulated panels

Across both seed sets, the pooled count was 536–1,253 on all 256 stimulated contacts and exactly zero on all 32 omissions. The opposite panel never emitted a spike. On 49zzho the unchanged reward rule plus pooled activity classified 64 rewards, 64 negative contacts and 16 omissions correctly. This is a property of the simulation stimulus design. Even one spontaneous receptor spike on a missing contact could change the decision. A negative taste panel and absence of stimulation are operationally different here.

[49zzhv](49zzhv-neutral.md) tests whether withholding the negative update helps independent walks. Run experiments/05_learning/49zzhu_presence.py. [Contacts](49zzhu-contacts.csv) · [Group ranges](49zzhu-groups.csv) · [Criteria](49zzhu-gates.csv)
