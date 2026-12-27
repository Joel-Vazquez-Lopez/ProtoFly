# 49zzah · Does sugar reach PAM during physical contact?

## Plan before recording

Experiment 47 found no PAM activation with isolated sugar. The moving system has concurrent odour input, ongoing spiking and a different taste setup. Replay every original 49zzw fork, both move and stay arms, restoring the recorded pre-fork memory and seed. Include every annotated cell whose type begins with PAM and is present in the model. Record all its spikes during the last 900 ms of taste and its membrane voltage at 1 ms intervals over that window after integration and before thresholding. Make no changes to gain, threshold, weights, movement or stimulation. Use the existing 20 taste inputs. Verify original whole-brain sniff counts, scores (absolute tolerance 1e-7), path (absolute tolerance 1e-7), choice, contact and exact MN9 counts or abort interpretation. Each pair must have one sugar and one empty contact.

Primary test: total PAM spikes must be higher with sugar in at least 7/8 pairs, at least 3/4 per initial reward, with at least 10% of the population firing on sugar in at least 6/8 and an average active fraction gain of at least five percentage points. Report hemispheres separately. Also check the initial 100 ms of taste for transient spikes. Passing warrants fresh testing only. No replacement of MN9 from these replays.

If spiking fails, test whether mean voltage across PAM cells increases by at least 0.1 mV on average with positive changes on at least 7/8 pairs, including 3/4 per initial reward. Report left and right, sampled peak distances to threshold and per-cell counts. Sampled peaks can miss brief crossings. If there is a voltage effect without spiking, investigate incoming drive before changing the model. If neither passes, locate the first weak stage on the taste pathway. No causal claim about individual routes or living animals.

## Results

All 16 physical replays verified. Neither the spike criterion nor the voltage criterion passed. There was background PAM firing during ongoing odour and movement. Sugar did not consistently recruit it. Only 7 or 8 of 307 PAM cells fired per contact, far below the required 10%. Mean early counts over the first 100 ms were 7.125 in both conditions.

| PAM population | Mean empty spikes | Mean sugar spikes | Pairs with increase | Mean voltage shift | Pairs with voltage increase |
|---|---:|---:|---:|---:|---:|
| All 307 | 73.750 | 70.875 | 3/8 | −0.0093 mV | 1/8 |
| Left 154 | 21.750 | 20.625 | 4/8 | −0.0109 mV | 4/8 |
| Right 153 | 52.000 | 50.250 | 2/8 | −0.0077 mV | 1/8 |

Mean active fraction changed from 2.484% to 2.443%. Closest sampled gaps were −0.040 mV left and −0.037 mV right. Negative gaps denote sampled threshold crossings before reset. Voltage was sampled every millisecond and spikes were counted at full simulation resolution. See [measurements](49zzah-cells.csv), [summary](49zzah-summary.csv) and [input paths](49zzai-taste-paths.md). Sugar in the measurement file denotes actual stimulation, not odour identity.

Run from the root with 49zzw archives and the existing brain and body environment.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --reward-probe
done
.venv/bin/python "$D/49zzah_reward.py"
```
