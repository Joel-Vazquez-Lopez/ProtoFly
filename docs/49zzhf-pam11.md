# 49zzhf · Can the CB0631 connection recruit left PAM11?

## Plan before analysis

Use the 112 original 49zzhd contacts. Verify fixed signed PAM11 input counts against 49zzha, the CB0631 weight and lack of other positive arrivals. Replay CB0631 from rest with the frozen 49zzhe gain using 0.1 ms steps, 1.8 ms delay, reset to rest with zero drive and 2.2 ms refractory period. Check first crossings against 49zzhd. Inject the resulting spikes into the fixed PAM11 input and test its first threshold crossing, with and without other inputs. Require 49zzhd group reliability and zero control detections. No recurrence, pre-contact state or live edits.

Independently bound the voltage from this one connection for any spike train respecting the refractory period. Sum the maximum passive kernel value in each consecutive 22-tick age block across one second, since each block contains at most one spike. Require this bound to exceed 7 mV for the connection alone to be viable from rest. If it fails, report the minimum multiplier implied by the bound and the observed peaks. Do not fit a second gain.

## Results · left PAM11 cannot cross from this connection alone

The frozen replay emitted 168 CB0631 spikes on A, 41 on B and 389 on full LB3c. No control evoked a spike. Only right MBON11 supplied any other recorded arrivals to left PAM11, all inhibitory. The strongest hypothetical CB0631 response lifted PAM11 by just 0.58837 mV, alone or with recorded background. No PAM11 crossing occurred.

With the existing weight of five, even the sum of the best possible kernel value in each 22-tick age block is just 3.31916 mV over one second. A multiplier greater than 2.109 (rounded) would be necessary even under this optimistic bound. This does not imply it would suffice. No second gain was applied. The result holds from rest without additional excitation. [49zzhg](49zzhg-convergence.md) checks other short positive routes.

Run experiments/05_learning/49zzhf_pam11.py. [Contacts](49zzhf-contacts.csv) · [Bounds](49zzhf-summary.csv) · [Replay](49zzhf-replay.npz)
