# 49zzda · Is the missing contrast sufficient to recruit CB0631?

## Plan before analysis

Use the 32 verified 49zzcz recordings. Repeat the late-window voltage recurrence twice per window with the same measured initial v and g. First reproduce the full recorded trace to 1e-6 mV. Then exclude only arrivals from left AN_GNG_30 (720575940655014049), retaining its earlier effects in initial state. Freeze all other timing. Require removed kicks nonnegative and edited voltage never above original beyond numerical tolerance. Verify the change in mean voltage against 49zzcz attribution. Do not edit the live graph.

Call the paired contrast restored if the edited LB3c minus LB3d mean voltage change is ≥0.1 mV with ≥7/8 positive and ≥3/4 per initial reward separately in both cohorts. Report both peak gaps and near-threshold recruitment (LB3c within 1 mV in ≥6/8 per cohort). Removing positive input cannot raise the peak. Treat the contrast and absolute recruitment as distinct. If contrast recovers without recruitment, use a separate upper-bound plan on all inhibitory input before considering a network intervention.

## Results

The fixed-input subtraction restored contrast in both cohorts. Gains were +0.634 mV in bp (7/8 positive, 4 and 3 by parity) and +0.773 mV in bs (8/8). This came entirely from lowering LB3d voltage. LB3c remained unchanged, with zero near-threshold cases in either cohort. The closest LB3c / LB3d gaps after subtraction were 11.261 / 9.464 mV and 9.176 / 12.000 mV respectively. This does not predict the response of the recurrent network to a disconnection.

[Windows](49zzda-windows.csv) · [Summary](49zzda-summary.csv) · [Bounds](49zzdb-ceiling.md). Run `.venv/bin/python experiments/05_learning/49zzda_exclusion.py`.
