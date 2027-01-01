# ![ProtoFly — From connectome to communication](docs/protofly.svg)

**Can digital fruit flies invent signals together?** ProtoFly starts with the wiring of a fruit fly brain. The long-term test is whether five flies can learn to coordinate without a shared vocabulary, predefined signals or a language-specific objective.

[Research question](docs/research_question.md) · [Roadmap](docs/roadmap.md) · [Cooperation design](docs/cooperation.md) · [Experiment log](docs/learning.md) · [Run locally](#run-locally)

## Why would the flies communicate?

In the [planned two-fly experiment](docs/cooperation.md), one fly can smell which door leads to food. Only its partner can open a door. Both get food for a correct choice. We will test whether choices depend on information from the partner by blocking interaction and replaying unrelated behaviour. No signal is assigned a meaning in advance.

## What happens without food or odour?

From rest, the simulated brain stays silent. After five seconds of artificial walking drive, two runs kept moving intermittently through the rest of the minute. Both flies circled left about 18 times. Mirroring the steering commands reversed the circles.

With matched bilateral stimulation, the right steering neuron fired first on both histories. The left took a lasting lead within 80 ms. Removing 12 connections nearly eliminated the bias in short tests but weakened odour steering.

An optional motor correction reduced net circling by **84–86%** in two empty-arena body replays. Separate tests preserved over 95% of strong odour steering contrast, but the flies often stopped walking. [See the measured paths and restart tests](docs/balance.md).

[See the paths, neural activity and steering tests](docs/autonomy.md)

[Walking after odour withdrawal](docs/recovery.md) · In eight additional paired tests, walking commands returned within 750 ms with sensory adaptation and stayed off in every untreated control. Six adapted histories passed the joint walking and steering checks. The left-first group fell short of its replication target.

### Can the fly change direction without a cue clock?

In [A54 body replays](docs/phase2-a54.md), the simulated fly turned the correct way after **16 of 16 odour reversals**, up from 13 of 16. A hand-set rule clears the previous steering command when antenna activity reveals a strong new dominant side. The motor neurons determine which way to turn.

Fourteen replays passed every physical check. One missed the initial right turn and one fell short of the final walking target. The eight neural histories were each replayed in both orders with fixed stimulus timing. The controller received no schedule.

[A55 tested unpredictable changes](docs/phase2-a55.md) in 16 fresh histories. The rule detected every strong switch. The body turned correctly on **35 of 40 reversals**, up from 30 with the original filter. Nine histories passed all physical checks, below the target of 12. These replays used recorded neural activity, so movement could not change what the fly smelled.

[A56](docs/phase2-a56.md) let two consecutive windows of moderate forward activity start walking. On the same histories, complete physical passes rose from 9 to 13 of 16 and correct reversals from 35 to 37 of 40. The rule is hand-set.

**[A57 independent validation](docs/phase2-a57.md) failed.** Across 16 fresh 12-second histories with noisy, irregular odour changes, the A56 rule increased median speed by 15% but completed 104 of 135 reversals correctly versus 110 with the earlier walking rule. One simulated body overturned. No A56 history passed every physical check.

### Can the fly restart without falling?

[A58–A66](docs/recovery.md) traced an overturn to the first swing after a pause. The body rose while two feet were lifting. Changing where the feet landed or how far they reached down left a trade-off between balance and steering.

[A72](docs/phase2-a72.md) slowed the steering change at selected restarts and used recent antenna activity to suppress brief walking bursts. All **16 of 16** development replays stayed upright and paused, including the fly that previously fell.

**[The independent test failed](docs/phase2-a75.md).** On 16 new histories, clean pauses improved from 12 to 16. Both controllers stayed upright and made the same **105 of 133** reversals correctly. Neither completed a history with every required behaviour. No control fly fell, so protection against new falls remains unconfirmed.

On the original development histories, [briefly retaining a motor burst](docs/phase2-a82.md) improved sustained turns from 92 to 98 of 135. The estimate remains uncertain. [One extra walking step](docs/phase2-a83.md) then cost seven correct reversals. Neither change has been validated on fresh histories.

[Read the full A67–A84 report, including matched steering tests and negative results](docs/phase2-a67-a84.md)

### Does the choice of swinging legs explain missed turns?

[Matched starting states in A85–A90](docs/phase2-a85-a90.md) let us change the gait schedule while keeping body position, momentum and foot contacts identical at the start. A smooth switch recovered four of six missed turns. Switching the other way recreated none. In continuous replay both sensory-triggered rules kept 16/16 upright but got 111/135 turns right, below 115/135 with motor memory alone.

[A91 tested what lasts after a switch](docs/phase2-a91.md). When the original gait schedule returned, the amount of rotation still changed by at least 0.05 rad in 60 of 168 later comparisons. Direction changed in only four, compared with 31 when the shifted schedule persisted. [A92](docs/phase2-a92.md) traced one brief balance dip. Neither intervention improved steering.

[A93 swapped horizontal velocity](docs/phase2-a93.md) at the start of later turns. Only one of 336 swaps changed rotation by at least 0.05 rad. None of 60 large steering differences shrank by half in both directions. [A94](docs/phase2-a94.md) found larger effects during walking, but the imposed velocity changes were also much larger.

[A95 exchanged initial turning rates](docs/phase2-a95.md) at the same checkpoints. All 336 interventions stayed upright. None of the 60 large gaps shrank by half in both directions. [Right-front joint angles](docs/phase2-a96.md) tracked larger differences in steering, but the [follow-up comparison](docs/phase2-a97.md) fell short after matching walking state and the other legs.

[A98 directly adjusted each front leg](docs/phase2-a98.md) in both directions from identical starting states. All 532 active pulses preserved balance. None corrected a missed turn, and two cost a previously correct turn. [A99](docs/phase2-a99.md) found that larger vertical force changes did not consistently produce larger steering changes.

[A100](docs/phase2-a100.md) measured the turning forces from all six legs. [A101](docs/phase2-a101.md) found that walk commands covered a median **80% of successful turns and 35% of misses**. [A102](docs/phase2-a102.md) found different problems on each side. Steering while walking already favoured left on 11 of 12 left misses, but favoured right on only 1 of 8 right misses.

[A103](docs/phase2-a103.md) traced steering to the gait. [A104](docs/phase2-a104.md) removed steering from matched starts. After [A105’s smooth fade](docs/phase2-a105.md), **all 16 histories had a rightward median turn**. Steering helped in eight selected left misses, but the fly still turned right. [A106](docs/phase2-a106.md) matched the walking and pause schedules from neutral starts. Previous steering, including the fade, added a median **10.3° of rightward rotation**. Uninterrupted walking showed a smaller drift after the first second.

[A107](docs/phase2-a107.md) separated the fly’s starting state from the last 50 ms of steering. With smooth command changes, previous movement added **9.0° of rightward rotation** after steering ended. The final fade added 0.13°. [A108](docs/phase2-a108.md) exchanged body and leg velocities at identical gait phases. After steering ended, the fly’s retained configuration contributed **8.77°** of rightward rotation and transferred motion contributed **0.14°**. [A109](docs/phase2-a109.md) found identical held joint targets across 79 matched pauses. Disabling ongoing balance corrections increased rightward rotation in both histories. The cause of the extra drift remains open.

[A110](docs/phase2-a110.md) traced all six legs after steering ended. The front pair produced extra rightward torque. Middle-leg loading and hind-foot placement also tracked drift. No pair passed both geometry and force checks, so the cause remains open.

[A111](docs/phase2-a111.md) tested four small front-foot adjustments. All preserved balance, but none reliably reduced drift. In the unchanged controls, the left front foot contacted the ground after the adjustment would have ended in all 214 complete left-front windows.

[A112](docs/phase2-a112.md) held each adjustment until the foot sensed ground contact. The left foot landed 26–29 µm farther in the requested direction than with fixed release. All four patterns preserved balance, but the best median drift reduction was only 0.26° against a 2.86° target.

[A113](docs/phase2-a113.md) traced the extra front-leg torque to changes in sideways ground force during stance. The force contribution was rightward in all 16 history medians and tracked the size of the drift. The fore–aft contact location contributed little directly. A causal intervention remains open.

[A114](docs/phase2-a114.md) let each front leg yield to sensed sideways pressure. Balance and steering stayed within tolerance, with two fewer correct right turns. Drift improved by a median 0.45° against a 2.86° target. The interval included zero.

[A115](docs/phase2-a115.md) tested whether sharing recent loads between front legs improved control. Sharing changed commands on every eligible drift trial but produced essentially zero drift reduction. All flies stayed upright and 114/135 odour turns were correct, one fewer than sham.

## What one fly can do

**8 of 10 runs reached food.** In eight-second trials, the simulated fly found the patch in all five runs with the source on the left and three of five with it on the right. Seven stayed after arrival. One left and returned. Activity in the feeding neuron MN9 rose three- to sixfold on food.

| Stage | What the experiments show |
| :--- | :--- |
| [Brain](docs/phase0_closeout.md) | A Brian2 model uses FlyWire connectivity and leaky integrate-and-fire neurons. In the intact model, odour suppresses walking. |
| [Body](docs/embodiment.md) | With four DNge054 → DNg100 connections disabled, the brain steers a NeuroMechFly body using a gait trained in simulation. Experiment 46d used hand-set drive `min(1, DNg100 spikes / 8)` and turn gain `0.4`. |
| [Learning](docs/learning.md) | **Step 3 of 9 remains open.** The engineered memory passed its neural tests at two intensities. A live pilot reversed preference using a hand-built memory updated by taste. Biological learning and group experiments remain open. |

### Does the first taste change where the fly walks next?

**All 16 histories succeeded with either reward assignment.** In [two-walk trials](docs/49zzhp-walks.md), the simulated fly reached the rewarded odour on 16/16 second walks. Clearing memory gave 7/16 correct decisions. With [the opposite taste on the same first approach](docs/49zzhq-opposite.md), the fly reversed its next choice in all 16 histories and again reached the rewarded odour every time.

A program counts spikes from three cells to update memory. A calibrated reader chooses between two odours. The brain and body reset between walks. [Tracing 49 silent cells](docs/49zzhi-candidates.md) left the native dopamine pathway unresolved.

### Can the fly follow an unpredictable change in reward?

**The fly reached the new odour on the next walk after 16 of 16 hidden switches** in [eight fresh 20-walk histories](docs/49zzhx-fast.md). It returned after all 16 one-visit omissions. The simulation makes negative taste distinguishable from silence. An engineered update uses that difference to discard old evidence after negative taste and let memory decay during an omission.

The fly chose correctly on 137/160 walks overall. A [simple strategy](docs/49zzhy-benchmark.md) that switches only after negative taste scored 139/160 from the same opening choices. This limits what the two-odour result establishes about learning.

#### Earlier reversal tests

**In eight fresh histories the fly returned to the familiar odour 7 of 8 times after one empty patch.** Each history then split in two. Sugar moved in one branch and stayed in the other. In [13 of 16 late comparisons](docs/49zzw-balanced.md) both branches reached their own reward. One history missed both late comparisons, so the test failed its consistency requirement.

![Contact outcomes before and after the hidden switch](docs/49zzw-contacts.png)

In [four subsequent histories](docs/49zzak-live.md), all four returned after an empty patch. When sugar moved, two found it after one more episode and two after two. In the [matched stay controls](docs/49zzal-stay.md), all 16 contacts remained on the original reward. Both branches succeeded on 8/8 late comparisons. The stay controls were planned after seeing the move results. The [independent replication](docs/49zzam-replication.md) reached 12/16 late pairs but missed its minimum for histories starting on DM1 (5/8). In [matched position swaps](docs/49zzao-layout.md), DM1 won 20/20 choices on the left and 11/20 on the right.

### Where does the DM1 signal weaken?

Three right mushroom body output neurons (MBONs) responded consistently to DM1 reward history. On [12 paths to steering and walking neurons](docs/49zzx-paths.md), nine first lost that consistency at the first relay and three at the next. [CB1308’s voltage rose](docs/49zzad-voltage.md) with DM1 reward, but the cell stayed silent. In others, [opposing inputs](docs/49zzac-input.md) reduced the signal.

![DM1 responses along twelve paths to left and right motor neurons](docs/49zzx-motor.png)

The current fly chooses using a calibrated score from right MBONs, then steers with receptor feedback. The paths above were recorded in parallel. On [all three late misses](docs/49zzaa-late.md), reward history raised DM1’s relative score, but DM4 still won. Separate odour samples, external memory and hand-set steering remain part of the controller.

The [earlier four histories](docs/49zzp-random.md) had 8/8 successful late comparisons and 2/4 returns. The new test balanced location and presentation order. Its early DM1 error gap fell below the prespecified replication threshold.

### Does sugar activate the reward pathway?

In [eight matched contact pairs](docs/49zzah-reward.md), sugar increased total firing across 307 PAM dopamine neurons only three times. [Tracing the taste pathway](docs/49zzai-taste-paths.md) found nine reliable first relays. None of the 719 selected paths carried a consistent response through the second connection. [Six silent relays](docs/49zzau-baseline.md) responded electrically to sugar but began far below firing threshold. A [fresh test of two taste rules](docs/49zzap-live.md) found that perfect taste detection still left two of four DM1 returns wrong. That experiment retained the original feeding-neuron rule.

In a [temporary circuit intervention](docs/49zzax-recurrent.md), silencing 19 negative inputs made one relay fire on all eight sugar contacts and none of eight empty contacts. Its downstream dopamine neuron [received a small voltage increase](docs/49zzay-pam.md) and remained silent. How to recruit a reliable native reward signal remains open.

### Can the fly choose from spikes alone?

**The fly learned a preference in one paired test, but the result did not repeat on fresh seeds.** With stronger modulation of existing Kenyon cell connections, it reached the intended patch on 10/11 acquisition and late reversal trials against 5/11 without updates. On [fresh seeds](docs/49zzh-transfer.md) it reached 8/11 against 6/11. Neither fresh history returned to the familiar odour immediately after sugar was withheld.

![Contacts in two cohorts, each with a matched no-update control](docs/49zzh-contacts.png)

The [paired test](docs/49zzf-gain.md) used the same 12 seeds for two reward schedules. The choice relied on spike counts from 30 mushroom body output neurons (MBONs). [Two right MBON07 cells and one right MBON02](docs/49zzg-sides.md) contributed most to the change in score. The fly still samples the odours separately before it walks. A supervised reader chooses the channel, a hand-set rule steers, and taste updates an external memory that changes synaptic strengths.

### What happens when sugar is missing just once?

**Both simulated flies returned to the familiar odour after one empty patch.** In [the live KC experiment](docs/49zza-live-kc.md), sugar disappeared for episode 5 and returned for episode 6. Later it moved to the other odour. The two sequences changed preference one and two episodes after the move. One weak taste response also caused a premature switch.

![Measured taste activity and patch choice before and after the reward moved](docs/49zza-taste.png)

The experiment changed existing connections from Kenyon cells to mushroom body output neurons. The controller compared their input with an unmodified reference to choose an odour. It still relies on an engineered learning rule and readout. The [omission screen](docs/49zw-omissions.md) shows the trade-off between tolerating an empty patch and switching quickly after a real change.

### Reversing preference after an empty patch

**Both simulated flies changed their choice one episode after the sugar moved.** In [the live taste pilot](docs/49zv-taste.md), each sequence began with empty memory. The source positions alternated. Sugar moved to the other odour after episode four. Both flies returned to the previously rewarded odour, found no sugar, then reached the new rewarded odour in all six remaining trials.

![Patch reached and measured feeding-neuron spikes across both sequences](docs/49zv-taste.png)

Each contact stimulated the simulated taste system. A hand-built memory stored the pursued odour pattern with a positive or negative sign based on MN9 activity. That trace persisted between episodes while the brain and body reset. These two paired sequences demonstrate an engineered response to experience. Whether the neural circuit can acquire this preference on its own remains open.

### Following a rewarded odour with live feedback

**The simulated fly reached the rewarded patch first in 8 of 8 trials** in a [two-seed pilot](docs/49zs-mixture.md). Switching reward changed the first patch reached in all four paired comparisons. Each trial began with two separate odour samples. During walking, both odours stimulated the same running Brian2 brain. Every 100 ms the body’s position and heading updated the sensory rates.

![Live approach to DM1 and DM4 in both source layouts](docs/49zs-live.png)

The controller ranks two supervised memory scores, then steers with receptor activity from the selected channel. The four no-update trajectories reached a patch but did not change with the reward label. That earlier pilot used fixed reward histories and separate initial samples. [The larger recorded-response experiments](docs/49zq-replication.md) include controls and a reproducible failure on weak left-side DM4.

### Steering with two distinct odours

**46 of 48 body replays turned toward the stimulated side.** Each odour combined its own sensory channel with a shared component. The first run missed two left turns for DM4. On [fresh seeds](docs/49w-repeat.md), all 24 turns were correct. The brain received fixed sensory input for each trial, then a simulated body replayed the recorded commands for 0.9 seconds. These trials test steering without live sensory feedback or learned preference.

![Body trajectories for both odours in the initial and repeated tests](docs/49w-trajectories.png)

### Odour memory without discarding shared cells

**At the trained intensity, the response to the rewarded odour fell by 53.64% for DM1 and 51.21% for DM4.** In [49z](docs/49z-context.md) the other odour’s target spike count stayed at baseline in every held-out trial. Reversing the reward reversed which response changed.

![Output changes for the two reward assignments and shared-cell comparison](docs/49z-output.png)

Many Kenyon cells respond to both odours. Earlier rules weakened a cell’s output whenever it fired. In 49z each mushroom body output neuron first compares 200 ms of activity from its own inputs with stored examples of reward and omission. A match reduces selected input weights for the next 700 ms. Preventing the shared cells’ weights from changing removed about 49 percentage points of the effect in both directions.

The detector uses hand-set timing, offline training, direct reward, a fivefold starting weight scale and an 80% reduction. It demonstrates an engineered memory mechanism in the simulation. The [body replays](docs/49z-body.md) showed no reliable reward-directed turning advantage.

At [half intensity](docs/49za-transfer.md), the frozen rule still passed the pooled spike thresholds, though interference returned on some trials. [The motor comparison](docs/49zb-motor.md) found that reward failed to improve steering consistently even before the controller applied its turn limits. Learned navigation and group communication remain open.

[Ten fresh seeds](docs/49zc-downstream.md) confirmed four downstream memory responses. Disabling [MBON09 → AL-MBDL1](docs/49ze-edge.md) reduced the reward contrast in AL-MBDL1 by 64–65% across both odours and both source sides. [Physical replay](docs/49zd-action.md) found no consistent change in speed, stopping, turn frequency or persistence.

### From memory to a stronger turn

**In 40 of 40 paired observations, the simulated fly ended closer to a lateral evaluation point when the sampled odour matched its reward history.** [49zh–i](docs/49zh-active.md) used ten new seeds, two odours and both source sides. The controller reads the source side from descending neurons and the reward match from four cells downstream of the mushroom body. It gives predicted matches stronger steering for 900 ms after sampling.

![Recorded positions during delayed steering for both source sides](docs/49zi-paths.png)

The experiment used a supervised decoder and hand-set gains. Seven distinct motor inputs produced the trajectories across all observations and controls. The fly received no sensory feedback as it walked. A descending-only memory decoder failed, and the four-cell decoder [lost accuracy at half strength](docs/49zj-transfer.md).

A [mixed-intensity controller](docs/49zk-mixed.md) also reads 30 mushroom body output neurons. On fresh half-strength trials it correctly classified reward matches in 80/80 observations. All 40 paired body comparisons improved in both turn and progress. Rightward progress remained smaller than leftward progress.

## Run locally

The [unit tests](tests/) need only Python 3.11+ and pytest. From the repository root, run

```sh
PYTHONPATH=src python -m pytest -q
```

For brain experiments, supply the following files separately. Paths are relative to the repository root.

```text
data/raw/flywire/neurons.csv.gz
data/raw/flywire/connections_princeton.csv.gz
../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv
```

To reproduce the first learning test in a Python environment, run

```sh
python -m pip install -e .
PYTHONPATH=src python experiments/05_learning/49_mb_learning.py
```

Body experiments also require FlyGym 2.1.1. We used a separate environment for them.

## Explore the project

- [Model code](src/protofly/) covers the connectome, neurons, sensors, environment and body.
- [Experiment scripts](experiments/) are numbered by phase. Match the number to the [research notes](docs/) for the plan, pass criteria, hand-set parameters and results.
- [Archived outputs](docs/archive/) cover experiments 22–24. Current raw logs stay local in `results/`.

The [licence file](LICENSE) is currently empty.
