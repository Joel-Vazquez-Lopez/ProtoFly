# 49zzhe · Transfer the frozen CB0631 multiplier

## Plan before analysis

Freeze gain 21.879920786727862 from 49zzhd. Apply its identical signed passive first-crossing replay to the 64 archived bp and bs full-panel recordings in 49zzdh and 49zzdj, absent from 49zzhd. Compare unchanged gain one. Check root order, input counts and baseline silence. Require ≥7/8 LB3c detections with ≥3/4 per initial reward and no LB3d false alarms in each cohort and seed condition. Report latency, peak and every failure. These are 16 approaches with two contact seeds each and no omissions. No tuning. A pass warrants checking if the downstream left PAM11 synapse can actually convey spikes. A failure prompts a bound on whether any common gain can handle both archives, without adopting a new gain.

## Results · passed both full-panel cohorts

The frozen multiplier gave 8/8 LB3c detections and zero of eight LB3d false alarms in each of bp original, bp reseeded, bs original and bs reseeded. Median first crossing was 52.4 ms (range 38.6–156.1 ms). At gain one neither panel produced a crossing. Recorded CB0631 was silent. A latency of −1 denotes no crossing.

These 64 full-panel contacts comprise 16 approaches with two contact seeds per approach and both panels per seed. They do not independently test partial stimulation or omission. The passive replay predicts a relay response with three altered weights. [49zzhf](49zzhf-pam11.md) tests downstream transmission.

Run experiments/05_learning/49zzhe_transfer.py. [Trials](49zzhe-trials.csv) · [Summary](49zzhe-summary.csv) · [Replay](49zzhe-replay.npz)
