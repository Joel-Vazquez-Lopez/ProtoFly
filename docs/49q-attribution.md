# 49q · Where does the 49n shortfall arise?

## Plan before analysis

Use the identical 49109–14 split. For each of the 13 target MBON types, sum baseline spikes, the signed spike loss under each matched reward assignment, and the paired DM1 loss under the earlier 49j deletion. Report the difference between the two DM1 losses by type. The original mask was trained on DM1 only, so there is no equivalent DM4 deletion benchmark. Report the minimum integer loss needed at 30%. Compare pooled absolute KC spike-weight input removed to each type, calculated from baseline spikes and nonzero model weights. Ignore timing, recurrence and changes in KC activity after expression for that proxy.

Call a type dominant for the DM1 shortfall against the deletion if the deletion passes on this exact split and the type accounts for over half the net difference. If the deletion itself misses 30%, classify this split as insufficient evidence that the shortfall is unique to the new rule. Also report whether both reward assignments produce a larger fractional loss for their rewarded odour than the opposite assignment on ≥5/6 paired seeds per odour. This secondary check on specificity cannot override the 49n gate.
