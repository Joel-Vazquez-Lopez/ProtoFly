# 49zzge · What would be required for a PAM spike to teach the model?

## Plan before analysis

Verify the default network sign table, the synapse state and the presynaptic handler against the checked-in source. Compare neuron labels in the local raw table with all 49zzfy raw and modeled edge weights. Count missing labels separately. Require a spike-triggered weight change or a PAM-dependent term in the active learning update to claim an implemented direct teaching mechanism. Distinguish ordinary influence on spike counts from a direct plasticity signal.

As an explicitly hand-set diagnostic, retain the recorded 49zzcs KC multipliers only at MBONs reached by each 49zzgb greedy prefix of one through five cells. At fixed KC counts, measure absolute weighted reduction retained by side and at nonzero reader targets. Require ≥80% in all three groups. Separately count single-contact gates from the 49zzgb events using any spike by a prefix member. Require ≥7/8 LB3c detections with ≥3/4 per initial reward in each cohort and panel subset and full, with no control or omission detections. Include all 307 PAM and bilateral late CB0573 as controls. A structural pass with no effective gate cannot justify a live native-learning claim. If a small prefix preserves most reduction, test whether its target restriction preserves odor-specific information under the existing feedback rule before considering any new teaching mechanism.

## Results · no direct PAM teaching mechanism

The default network in src/protofly/connectome/network.py assigns DA sign +1, computes a static weight proportional to signed synapse count and handles each presynaptic spike with `g += w`. Neither the handler nor the synapse model changes a KC weight on PAM firing. The 49zzfy trace audit independently reproduced the external update. The raw neuron table labels 261 of these PAM roots DA and leaves 46 unlabelled. The inferred signs reproduced all 1,830 contacts, including 34 zero weights. Missing labels cannot establish transmitter identity.

The first two roots cover 12 targets with 80.92% left, 85.27% right and 94.88% reader-target reduction. No prefix through five produced a spike in any contact. Pooling every PAM with an any-spike rule detected 48/48 LB3c but also all 64 controls. The late bilateral CB0573 control detected 47/48 with zero false alarms. Its coverage columns are placeholders because no PAM mask applies. This exposes separate gaps in activation and the learning mechanism.

Run 49zzge_mechanism.py. [Labels](49zzge-labels.csv) · [Prefix checks](49zzge-summary.csv)
