# 49zzhf · Can the CB0631 connection recruit left PAM11?

## Plan before analysis

Use the 112 original 49zzhd contacts. Verify fixed signed PAM11 input counts against 49zzha, the CB0631 weight and lack of other positive arrivals. Replay CB0631 from rest with the frozen 49zzhe gain using 0.1 ms steps, 1.8 ms delay, reset to rest with zero drive and 2.2 ms refractory period. Check first crossings against 49zzhd. Inject the resulting spikes into the fixed PAM11 input and test its first threshold crossing, with and without other inputs. Require 49zzhd group reliability and zero control detections. No recurrence, pre-contact state or live edits.

Independently bound the voltage from this one connection for any spike train respecting the refractory period. Sum the maximum passive kernel value in each consecutive 22-tick age block across one second, since each block contains at most one spike. Require this bound to exceed 7 mV for the connection alone to be viable from rest. If it fails, report the minimum multiplier implied by the bound and the observed peaks. Do not fit a second gain.
