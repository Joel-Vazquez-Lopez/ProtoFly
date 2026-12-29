"""49zv. Contact-contingent taste reinforcement across episodes."""
import argparse
import gc
from importlib import import_module
from pathlib import Path

import numpy as np
from brian2 import Hz, ms, seed, PoissonGroup, Synapses
from protofly.connectome.known_neurons import FEEDING_MOTOR_NEURONS
import ast

loop = import_module("49zl_loop")
OD = ("DM1", "DM4")


def main(block, synaptic=False, kc=False, spikes=False, control=False, strong=False, fresh=False, right_only=False,
         stay=False, full_stay=False, randomized=False, resample=False, cross=False, balanced=False, reset_probe=False, voltage=False,
         omission_probe=False, retention=False, reward_probe=False, taste_check=False, live_taste=False, taste_stay=False, replicate=False, taste_replay=False, swap_layout=False, paired_taste=False, taste_voltage=False, return_swap=False, taste_baseline=False, balance=False, release_probe=False, recurrent_probe=False, pam_probe=False, apl_probe=False, relay_probe=False, bilateral_probe=False, subtype=None, subtype_replication=False, pair_cut=False, subsets=False, subtype_live=False, symmetric_sniff=False, reference_control=False, proxy_control=False, repeat_proxy=False, second_reversal=False, memory_control=False, hidden_omission=False, fresh_events=False, correct_sign=False, two_spike_events=False, relay_voltage=False, relay_timing=False, pam_events=False, contact_noise=False, before_events=False, odour_drive=None, terminal_cut=False, boundary_voltage=False,relay_gain=False,dpm_voltage=False,transfer_events=False,absence_events=False,dose_events=False,matched_relays=False, restricted_targets=False, complementary_targets=False, independent_targets=False, freeze_leader=False, freeze_peer=False, first_update=False, pair_only=False, pair_live=False, trio_events=False, trio_walks=False, opposite=False, long_trio=False):
    if pair_live:
        assert not (independent_targets or first_update or pair_only or freeze_peer or freeze_leader)
        independent_targets = True
    if pair_only:
        assert not first_update
        first_update = True
    if first_update:
        assert not (freeze_peer or freeze_leader or independent_targets)
        independent_targets = True
    if freeze_peer or freeze_leader:
        assert not independent_targets
        independent_targets = True
    if independent_targets:
        assert not (restricted_targets or complementary_targets)
        restricted_targets = True
    if complementary_targets:
        assert not restricted_targets
        restricted_targets = True
    if restricted_targets:
        assert two_spike_events and not any((transfer_events,absence_events,dose_events,matched_relays))

    if matched_relays:
        assert not dose_events
        dose_events = True
    if dose_events:
        assert not (transfer_events or absence_events)
        dose = import_module('49zzff_dose')
        transfer_events = True
    if absence_events:
        assert not transfer_events
        transfer_events = True
    if transfer_events:
        assert block==0 and (fresh_events or two_spike_events)
    if dpm_voltage:
        assert boundary_voltage and subtype in ('LB3c','LB3d') and not relay_gain
    if relay_gain:
        assert boundary_voltage and subtype in ("LB3c","LB3d")
    if boundary_voltage:
        assert (contact_noise or pam_events) and not before_events and not terminal_cut
    if terminal_cut:
        assert subtype and not any((before_events,contact_noise,pam_events,relay_timing,relay_voltage,pair_cut,subsets,odour_drive))
    if odour_drive:
        assert subtype=="LB3c" and not any((before_events,contact_noise,pam_events,relay_timing,relay_voltage,pair_cut,subsets))
    if before_events:
        assert not contact_noise and not pam_events
        pam_events = True
    if contact_noise:
        assert not pam_events
        pam_events = True
    if pam_events:
        assert subtype and not any((pair_cut,subsets,relay_timing,relay_voltage))
    if relay_timing:
        assert not relay_voltage
        relay_voltage = True
    if relay_voltage:
        assert subtype and not pair_cut and not subsets
    if two_spike_events:
        assert not fresh_events
        fresh_events = True
    if correct_sign:
        assert block==0 and not fresh_events and not hidden_omission and not memory_control and not second_reversal
        second_reversal = True
    if fresh_events:
        assert not hidden_omission and not memory_control and not second_reversal
        second_reversal = True
    if hidden_omission:
        assert not memory_control and not second_reversal
        second_reversal = True
    if memory_control:
        assert not second_reversal
        second_reversal = True
    if second_reversal:
        assert not proxy_control and not repeat_proxy
        proxy_control = True
    if repeat_proxy:
        assert not proxy_control
        proxy_control = True
    if proxy_control:
        assert not reference_control and not subtype_live
        subtype_live = True
    if reference_control:
        assert not subtype_live
        subtype_live = True
        reference = import_module("49zzce_control")
    if symmetric_sniff:
        assert not any((balanced,subtype_live,subtype,bilateral_probe))
        balanced = True
    if subtype_live:
        assert not any((subtype,paired_taste,bilateral_probe,taste_stay))
        paired_taste = True
    if subsets:
        assert subtype and not pair_cut and not subtype_replication
    if pair_cut:
        assert subtype and not subtype_replication
    if subtype_replication:
        assert subtype
        import_module("49zzam_replication").load()
    if subtype:
        assert not bilateral_probe and block==0
        bilateral_probe = True
    if bilateral_probe:
        assert not any((reward_probe,taste_voltage,taste_check,live_taste))
        reward_probe = True
    if apl_probe or relay_probe:
        assert not (apl_probe and relay_probe)
        assert not release_probe
        release_probe = True
    if pam_probe:
        assert not recurrent_probe
        recurrent_probe = True
    if recurrent_probe:
        assert not any((balanced, reset_probe, voltage, omission_probe, retention, reward_probe, taste_check, live_taste, taste_stay, replicate, taste_replay, swap_layout, paired_taste, taste_voltage, return_swap, taste_baseline, balance, release_probe))
        balanced = True
    if release_probe:
        assert not balance
        balance = True
    if balance:
        assert not any((balanced, reset_probe, voltage, omission_probe, retention, reward_probe, taste_check, live_taste, taste_stay, replicate, taste_replay, swap_layout, paired_taste, taste_voltage, return_swap, taste_baseline))
        balanced = True
    if taste_baseline:
        assert not taste_voltage
        taste_voltage = True
    if return_swap:
        assert block==0 and not swap_layout
        swap_layout = True
    if taste_voltage:
        assert not reward_probe and not taste_check
        reward_probe = True
    if paired_taste:
        assert not live_taste and not taste_replay
        live_taste = True
    if swap_layout:
        assert not any((balanced, reset_probe, voltage, omission_probe, retention, reward_probe, taste_check, live_taste, taste_stay, replicate, taste_replay))
        balanced = True
    if taste_replay:
        assert not live_taste
        live_taste = True
    if replicate:
        assert not any((balanced, reset_probe, voltage, omission_probe, retention, reward_probe, taste_check, live_taste, taste_stay))
        balanced = True
    if taste_stay:
        assert not any((balanced, reset_probe, voltage, omission_probe, retention, reward_probe, taste_check, live_taste))
        balanced = True
    if live_taste:
        assert not any((balanced, reset_probe, voltage, omission_probe, retention, reward_probe, taste_check))
        balanced = True
    if taste_check:
        assert not reward_probe
        reward_probe = True
    if reward_probe:
        assert not any((balanced, reset_probe, voltage, omission_probe, retention))
        balanced = True
    if retention:
        assert not any((balanced, reset_probe, voltage, omission_probe))
        balanced = True
    if omission_probe:
        assert not reset_probe and not balanced and not voltage
        balanced = True
    if voltage:
        assert not reset_probe and not balanced
        balanced = True
    if reset_probe:
        assert not balanced
        balanced = True
    if balanced:
        assert not any((randomized, resample, cross))
        randomized = True
    if cross:
        assert not resample
        resample = True
    if resample:
        assert not randomized
        randomized = True
    if randomized:
        assert not any((synaptic, kc, spikes, control, strong, fresh, right_only, stay, full_stay))
        spikes = strong = fresh = right_only = True
    if stay or full_stay:
        assert right_only and not control and not (stay and full_stay)
    if right_only:
        assert fresh
    if fresh:
        assert spikes and (strong or control)
    if strong:
        assert spikes and not control
    if control:
        assert spikes
    if spikes:
        kc = True
    assert not (kc and synaptic)
    extended = synaptic or kc
    first_seed = 492301 if fresh else 492201 if spikes else 492101 if kc else 492001 if synaptic else 491001
    if right_only:
        first_seed = 492401
    brain = import_module("49l_replay")
    mix = import_module("49r_mixture")
    memory = import_module("49zt_encounters").Memory()
    motor, pg, common = mix.lateral.prepare(brain, mix.add_common)
    roots = np.array(sorted(brain.index))
    ids, groups = import_module("49zu_pool").receptors(roots)
    sides = [brain.ann.set_index("root_id").side.reindex(roots[brain.glom[o]]).to_numpy() for o in OD]
    source = Path("experiments/00_connectome_validation/32_unlabelled_nt_diagnostic.py").read_text()
    sugar = ast.literal_eval(next(node.value for node in ast.parse(source).body
                                  if isinstance(node, ast.Assign) and
                                  getattr(node.targets[0], "id", None) == "SUGAR_REFERENCE"))
    targets = [brain.index[r] for r in sugar if r in brain.index]
    assert len(targets) == 20
    taste = PoissonGroup(len(targets), rates=0*Hz)
    links = Synapses(taste, brain.neurons, model="w : volt", on_pre="v_post += w")
    links.connect(i=np.arange(len(targets)), j=targets)
    links.w = brain.DEFAULT_PARAMS["w_syn"]*250
    if bilateral_probe:
        switch_panel = [import_module("49zzbn_balanced").connect(brain,roots,taste,links,targets,subtype,part)
                        for part in ([0,1] if subsets else [None])]
    if subtype_live:
        switches = [import_module("49zzbn_balanced").connect(brain,roots,taste,links,targets,typ)
                    for typ in ("LB3c","LB3d")]
        for switch in switches:
            np.testing.assert_array_equal(switch.links.j[:],switch.targets)
            np.testing.assert_array_equal(switch.links.i[:],np.arange(12))
    brain.neurons.rfc[targets] = 0*ms
    brain.net.add(taste, links)
    mn9 = [brain.index[FEEDING_MOTOR_NEURONS["MN9"][s]] for s in ("left", "right")]
    if synaptic:
        from brian2 import NeuronGroup
        rule = import_module("49zw_omissions")
        accumulator = NeuronGroup(1, "evidence : 1")
        readout = Synapses(brain.neurons, accumulator, model="strength : 1",
                           on_pre="evidence_post += strength")
        readout.connect(i=ids, j=np.zeros(len(ids), dtype=int))
        np.testing.assert_array_equal(readout.i[:], ids)
        readout.strength = 0
        brain.net.add(accumulator, readout)
    if spikes:
        edges = import_module("49zzc_reader").SpikeEdges(brain, roots, ids, right_only)
        edges.gain = 4 if strong else 1
        if reference_control:
            reference.verify(edges)
        if proxy_control:
            proxy = import_module("49zzch_live").Proxy(roots[edges.kc],roots[edges.targets])
    elif kc:
        edges = import_module("49zza_edges").Edges(brain, roots, ids)
    if reward_probe:
        reward = import_module("49zzah_reward").RewardMonitor(brain,roots,relays=taste_voltage,relay_voltage=relay_voltage,relay_timing=relay_timing,pam_events=pam_events,contact_noise=contact_noise,before_events=before_events,odour_drive=odour_drive,terminal_cut=terminal_cut,boundary_voltage=boundary_voltage,relay_gain=relay_gain,dpm_voltage=dpm_voltage)
    if live_taste:
        cb = [brain.index[root] for root in import_module("49zzaj_taste_check").ROOTS]
    if balance:
        recorder = import_module("49zzav_balance").Balance(brain,roots,apl=apl_probe,relay=relay_probe)
    if pam_probe:
        pam = import_module("49zzay_pam").Probe(brain)
    del brain.nd, brain.cd, brain.circ, brain.pre_t, brain.post_t, brain.ann
    gc.collect()
    if voltage:
        monitor = import_module("49zzad_voltage").attach(brain, roots)
    brain.net.store("start")
    body = loop.Physics()

    def stimulate(states, only=None):
        shared = np.zeros(len(common))
        for o, (near, right) in enumerate(states):
            scale = 1 if near else .5
            if only is not None and only != o:
                scale = 0
            side = ("left", "right")[right]
            if symmetric_sniff and only is not None:
                brain.pgs[OD[o]].rates = 60*scale*Hz
                shared += 30*scale
            else:
                brain.pgs[OD[o]].rates = np.where(sides[o] == side, 100, 20)*scale*Hz
                shared += np.where(common == side, 50, 10)*scale
        pg.rates = shared*Hz

    def observe(offset):
        cells = np.asarray(brain.mon.i[offset:])
        return np.bincount(cells, minlength=len(roots))

    if restricted_targets:
        restriction = import_module("49zzgg_live").Restriction(edges,roots,complementary_targets,freeze_leader,freeze_peer,pair_live)

    def trial(sd, layout, first_odor, observe_only=False):
        goals = np.stack([loop.sources(layout), loop.sources(1-layout)])
        body.reset()
        if synaptic:
            retained = np.array(readout.strength[:])
        brain.net.restore("start")
        if synaptic:
            readout.strength[:] = retained
        if restricted_targets:
            restriction.apply(edges)
        elif kc:
            edges.apply()
        seed(sd)
        order = [first_odor, 1-first_odor]
        initial = [(0, layout), (0, 1-layout)]
        observations, integrated = [], []
        for o in order:
            stimulate(initial, only=o)
            brain.net.run(100*ms)
            start = len(brain.mon.i)
            if synaptic:
                accumulator.evidence = 0
            brain.net.run(900*ms)
            if synaptic:
                integrated.append(float(accumulator.evidence[0]))
            if kc:
                activity = observe(start)
                if balanced:
                    edges.whole.append(activity.astype(np.int32))
                x, score = edges.sample(activity)
                if reference_control and edges.use_reference:
                    score = reference.score(edges,x)
                if proxy_control and edges.use_reference:
                    score = proxy.score(x,activity[edges.targets])
                observations.append(x)
                integrated.append(score)
            else:
                observations.append(np.bincount(groups, weights=observe(start)[ids]))
        if kc:
            index, vector, scores = edges.choose(observations, integrated)
        elif synaptic:
            scores = np.asarray(integrated)
            index = int(scores[1] > scores[0])
            vector = rule.eligibility(observations, index)
            first = np.unique(groups, return_index=True)[1]
            weights = retained[first]
            np.testing.assert_array_equal(weights[groups], retained)
            np.testing.assert_allclose(scores, np.asarray(observations) @ weights, atol=1e-7, rtol=0)
        else:
            index, vector, scores = memory.choose(observations)
        if observe_only:
            return np.asarray(observations), np.asarray(edges.log[-2:]), scores
        chosen = order[index]
        direction = 1
        pose = np.array([0., 0., 0., 1.])
        walking, low, trace = True, 0, []
        for t in range(48):
            if t % 2 == 0:
                states = [loop.sense(pose, goal) for goal in goals]
                stimulate(states)
                offset = len(brain.mon.i)
                brain.net.run(100*ms)
                counts = observe(offset)
                cells = np.asarray(brain.mon.i[offset:])
                times = np.asarray(brain.mon.t[offset:]/ms)
                walk = np.histogram(times[np.isin(cells, motor[2:])],
                                    [2000+t*50, 2050+t*50, 2100+t*50])[0]
                assert walk.sum() == counts[motor[2:]].sum()
                diff = []
                for o in (0, 1):
                    identity = counts[brain.glom[OD[o]]]
                    diff.append(identity[sides[o] == "left"].mean()-identity[sides[o] == "right"].mean())
                if diff[chosen]:
                    direction = int(np.sign(diff[chosen]))
            count = walk[t%2]
            low = low+1 if count < 2 else 0
            walking = bool((walking and low < 2) or count >= 4)
            pose = body.advance((direction*.8, walking))
            distances = np.linalg.norm(goals-pose[:2], axis=1)
            trace.append([50*(t+1), *states[0], *states[1], *diff, direction, count, int(walking),
                          *pose, *distances])
            if distances.min() <= 5:
                break
        return chosen, vector, scores, observations, trace, pose, goals, order

    def outcome(pose, goals, vector, sugar_odor, omitted, part=0):
        d = np.linalg.norm(goals-pose[:2], axis=1)
        contact = int(d.argmin()) if d.min() <= 5 else -1
        spikes = -1
        if contact >= 0 and not control:
            stimulate([loop.sense(pose, goal) for goal in goals])
            if bilateral_probe:
                switch_panel[part]()
            if subtype_live:
                stimulus = 0 if omitted else 1 if contact==sugar_odor else 2
                if stimulus:
                    switches[stimulus-1]()
                expected_rates = dose.rates(part) if dose_events else np.full(20,100 if stimulus else 0)
                taste.rates = expected_rates*Hz
                panel_rates = np.asarray(taste.rates[:]/Hz)
                np.testing.assert_array_equal(panel_rates,expected_rates)
                drive = off_drive = 0
                for label,switch in enumerate(switches,1):
                    panel_weights = np.asarray(switch.links.w_[:])
                    if stimulus==label:
                        np.testing.assert_allclose(panel_weights,float(brain.DEFAULT_PARAMS["w_syn"])*250)
                        drive = int(panel_rates[:12].sum())
                    else:
                        off_drive += np.count_nonzero(panel_weights)
                assert off_drive==0 and (not stimulus or not links.w_[:].any())
            else:
                taste.rates = (100 if contact == sugar_odor and not omitted else 0)*Hz
            if terminal_cut or relay_gain:
                np.testing.assert_array_equal(taste.rates[:]/Hz,np.full(20,100))
                assert len(switch_panel[0].targets)==12
                np.testing.assert_allclose(switch_panel[0].links.w_[:],float(brain.DEFAULT_PARAMS["w_syn"])*250)
            if odour_drive:
                taste.rates = 0*Hz
                groups_odour = [brain.pgs[o] for o in OD]+[pg]
                if odour_drive!="on":
                    for group in groups_odour:
                        group.rates = 0*Hz
                if reward.withdrawal is not None:
                    reward.settings = reward.withdrawal.apply(brain)
                reward.rates = np.array([np.sum(group.rates[:]/Hz) for group in groups_odour]+[np.sum(taste.rates[:]/Hz)])
                assert reward.rates[-1]==0 and ((reward.rates[:3]>0)==(odour_drive=="on")).all()
            if relay_gain:
                offset = reward.boundary.amplify(brain)
            else:
                brain.net.run(100*ms)
                offset = len(brain.mon.i)
                brain.net.run(900*ms)
            response = observe(offset)
            spikes = int(response[mn9].sum())
            if subtype_live:
                return contact,spikes,*response[cb],stimulus,drive,off_drive
            if live_taste:
                return contact, spikes, *response[cb]
            if kc:
                edges.contact(vector, spikes)
            elif synaptic:
                readout.strength[:] = rule.update(np.array(readout.strength[:]), vector[groups], spikes)
            else:
                memory.contact(vector, spikes)
        if subtype_live:
            return contact,spikes,-1,-1,-1,0,0
        if live_taste:
            return contact, spikes, -1, -1
        return contact, spikes

    if resample:
        return import_module("49zzr_repeat").simulate(block, edges, trial, cross=cross)
    if balanced:
        schedule = import_module("49zzam_replication" if replicate else "49zzw_schedule").load()
        histories = [[0, 4, 2, 6], [1, 3, 7, 5]][block]
        edges.whole = []
        if correct_sign:
            return import_module("49zzcq_correction").simulate(edges,trial,outcome)
        if transfer_events:
            if dose_events:
                return dose.simulate(brain,roots,edges,trial,outcome,two_spike_events,matched=matched_relays,trio=trio_events)
            return import_module("49zzfc_absence" if absence_events else "49zzfa_transfer").simulate(brain,roots,edges,trial,outcome,two_spike_events)
        if long_trio:
            assert independent_targets and two_spike_events and restriction.keep.sum()==10788
            if long_trio in ("neutral","fast"):
                return import_module("49zzhv_neutral").simulate(block,brain,roots,edges,trial,outcome,fast=long_trio=="fast")
            if long_trio=="speed":
                return import_module("49zzhw_speed").simulate(block,edges,trial)
            if long_trio=="memory":
                return import_module("49zzht_memory").simulate(block,edges,trial)
            return import_module("49zzhr_long").simulate(block,brain,roots,edges,trial,outcome,branch=long_trio=="collision")
        if trio_walks:
            assert independent_targets and two_spike_events and restriction.keep.sum()==10788
            return import_module("49zzhp_walks").simulate(block,brain,roots,edges,trial,outcome,opposite=opposite)
        if first_update:
            return import_module("49zzgq_onestep").simulate(block,edges,roots,restriction,trial,outcome,pair_only=pair_only)
        if fresh_events:
            return import_module("49zzco_fresh").simulate(block,edges,trial,outcome,two=two_spike_events,restricted=restricted_targets,complement=complementary_targets,independent=independent_targets,freeze_leader=freeze_leader,freeze_peer=freeze_peer,pair_live=pair_live)
        if hidden_omission:
            return import_module("49zzcn_hidden").simulate(block,edges,trial,outcome)
        if memory_control:
            return import_module("49zzck_memory").simulate(block,edges,trial)
        if second_reversal:
            return import_module("49zzcj_second").simulate(block,edges,trial,outcome)
        if symmetric_sniff:
            return import_module("49zzbz_sniff").simulate(histories,edges,trial,sides,common)
        if pam_probe:
            return pam.simulate(histories,edges,trial,outcome)
        if recurrent_probe:
            return import_module("49zzax_recurrent").simulate(histories,edges,trial,outcome,brain,roots,mn9)
        if balance:
            return recorder.simulate(histories,edges,trial,outcome if release_probe else None)
        if return_swap:
            return import_module("49zzat_return").simulate(edges,trial)
        if swap_layout:
            return import_module("49zzao_layout").simulate(histories,edges,trial)
        if taste_stay:
            return import_module("49zzal_stay").simulate(block,edges,trial,outcome)
        if taste_replay:
            return import_module("49zzan_taste").simulate(block,edges,trial,outcome)
        if live_taste:
            return import_module("49zzak_live").simulate(block,edges,trial,outcome,paired=paired_taste,subtype_live=subtype_live,reference_control=reference_control,proxy_control=proxy_control,repeat_proxy=repeat_proxy)
        if reward_probe:
            return reward.simulate(histories,edges,trial,outcome,check=taste_check,baseline=taste_baseline,bilateral=bilateral_probe,subtype=subtype,repeat=subtype_replication,pair_cut=pair_cut,subsets=subsets)
        if retention:
            return import_module("49zzaf_retention").simulate(histories, edges, trial)
        if omission_probe:
            return import_module("49zzae_omission").simulate(histories,edges,trial)
        if voltage:
            return import_module("49zzad_voltage").simulate(histories,edges,trial,monitor)
        if reset_probe:
            import_module("49zzz_reset").simulate(histories, edges, trial, roots)
            return import_module("49zzab_original").simulate(block, edges, trial, roots)
        return import_module("49zzp_schedule").simulate(block, edges, trial, outcome,
                                                      (schedule, histories, roots), cohort="49zzam" if replicate else "49zzw")
    if randomized:
        return import_module("49zzp_schedule").simulate(block, edges, trial, outcome)

    tag = "49zzf" if strong else "49zzc_control" if control else "49zzc" if spikes else "49zza" if kc else "49zx" if synaptic else "49zv"
    if fresh:
        tag = ("49zzl" if right_only else "49zzh") + ("_control" if control else "")
    if stay or full_stay:
        tag = "49zzo_full" if full_stay else "49zzo"
    path = Path(f"results/exp{tag}_{block}.npz")
    if path.exists():
        return
    records, samples, trajectories = [], [], []
    episodes = range(block, 12, 2) if control else range(12 if extended else 8)
    if stay:
        start = 7+block
        with np.load(f"results/exp49zzl_{block}.npz") as r:
            records = r["records"][:start].tolist()
            samples = list(r["samples"][:start])
            paths = r["trajectories"]
            trajectories = paths[paths[:, 1] <= start].tolist()
            log = r["diagnostics"].reshape(12, 2, 31)
            for t, row in enumerate(records):
                edges.log.extend(log[t].tolist())
                idx, vector, _ = edges.choose(samples[t], row[-2:])
                assert idx == int(row[4]) ^ int(row[6])
                if row[7] >= 0:
                    edges.contact(vector, int(row[8]))
        episodes = range(start, 12)
    for t in episodes:
        chosen, vector, scores, obs, trace, pose, goals, order = trial(first_seed+t, t%2, (t//2)%2)
        sugar_odor = block if stay or full_stay else block ^ int(t >= (7+block if extended else 4))
        omitted = extended and t == 4
        contact, spikes = outcome(pose, goals, vector, sugar_odor, omitted)
        records.append([block, t+1, first_seed+t, t%2, order[0], sugar_odor, chosen, contact, spikes,
                        len(trace)*50, min(row[13] for row in trace), *scores])
        samples.append(obs)
        trajectories.extend([[block, t+1, *row] for row in trace])
        print(records[-1], flush=True)
    np.savez_compressed(path, records=records, samples=samples, trajectories=trajectories,
                        diagnostics=edges.log if kc else [])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--block", type=int, required=True, choices=[0, 1])
    parser.add_argument("--synaptic", action="store_true")
    parser.add_argument("--kc", action="store_true")
    parser.add_argument("--spikes", action="store_true")
    parser.add_argument("--control", action="store_true")
    parser.add_argument("--strong", action="store_true")
    parser.add_argument("--fresh", action="store_true")
    parser.add_argument("--right-only", action="store_true")
    parser.add_argument("--stay", action="store_true")
    parser.add_argument("--full-stay", action="store_true")
    parser.add_argument("--randomized", action="store_true")
    parser.add_argument("--resample", action="store_true")
    parser.add_argument("--cross", action="store_true")
    parser.add_argument("--balanced", action="store_true")
    parser.add_argument("--reset-probe", action="store_true")
    parser.add_argument("--voltage", action="store_true")
    parser.add_argument("--omission-probe", action="store_true")
    parser.add_argument("--retention", action="store_true")
    parser.add_argument("--reward-probe", action="store_true")
    parser.add_argument("--taste-check", action="store_true")
    parser.add_argument("--live-taste", action="store_true")
    parser.add_argument("--taste-stay", action="store_true")
    parser.add_argument("--replicate", action="store_true")
    parser.add_argument("--taste-replay", action="store_true")
    parser.add_argument("--swap-layout", action="store_true")
    parser.add_argument("--paired-taste", action="store_true")
    parser.add_argument("--taste-voltage", action="store_true")
    parser.add_argument("--return-swap", action="store_true")
    parser.add_argument("--taste-baseline", action="store_true")
    parser.add_argument("--balance", action="store_true")
    parser.add_argument("--release-probe", action="store_true")
    parser.add_argument("--recurrent-probe", action="store_true")
    parser.add_argument("--pam-probe", action="store_true")
    parser.add_argument("--apl-probe", action="store_true")
    parser.add_argument("--relay-probe", action="store_true")
    parser.add_argument("--bilateral-probe", action="store_true")
    parser.add_argument("--subtype",choices=["LB3c","LB3d"],help="all eight histories, use --block 0")
    parser.add_argument("--subtype-replication",action="store_true")
    parser.add_argument("--pair-cut",action="store_true")
    parser.add_argument("--subsets",action="store_true")
    parser.add_argument("--subtype-live",action="store_true")
    parser.add_argument("--symmetric-sniff",action="store_true")
    parser.add_argument("--reference-control",action="store_true")
    parser.add_argument("--proxy-control",action="store_true")
    parser.add_argument("--repeat-proxy",action="store_true")
    parser.add_argument("--second-reversal",action="store_true")
    parser.add_argument("--memory-control",action="store_true")
    parser.add_argument("--hidden-omission",action="store_true")
    parser.add_argument("--fresh-events",action="store_true")
    parser.add_argument("--correct-sign",action="store_true")
    parser.add_argument("--two-spike-events",action="store_true")
    parser.add_argument("--relay-voltage",action="store_true")
    parser.add_argument("--relay-timing",action="store_true")
    parser.add_argument("--pam-events",action="store_true")
    parser.add_argument("--contact-noise",action="store_true")
    parser.add_argument("--before-events",action="store_true")
    parser.add_argument("--odour-drive",choices=["on","off","restored","no-walk","no-walk-restored","cold","interrupt","corrected"])
    parser.add_argument("--terminal-cut",action="store_true")
    parser.add_argument("--relay-gain",action="store_true")
    parser.add_argument("--pair-live",action="store_true")
    parser.add_argument("--pair-only",action="store_true")
    parser.add_argument("--first-update",action="store_true")
    parser.add_argument("--freeze-peer",action="store_true")
    parser.add_argument("--freeze-leader",action="store_true")
    parser.add_argument("--independent-targets",action="store_true")
    parser.add_argument("--complementary-targets",action="store_true")
    parser.add_argument("--restricted-targets",action="store_true")
    parser.add_argument("--matched-relays",action="store_true")
    parser.add_argument("--dose-events",action="store_true")
    parser.add_argument("--absence-events",action="store_true")
    parser.add_argument("--transfer-events",action="store_true")
    parser.add_argument("--dpm-voltage",action="store_true")
    parser.add_argument("--boundary-voltage",action="store_true")
    args = parser.parse_args()
    main(args.block, args.synaptic, args.kc, args.spikes, args.control, args.strong, args.fresh, args.right_only,
         args.stay, args.full_stay, args.randomized, args.resample, args.cross, args.balanced, args.reset_probe, args.voltage, args.omission_probe, args.retention, args.reward_probe, args.taste_check, args.live_taste, args.taste_stay, args.replicate, args.taste_replay, args.swap_layout, args.paired_taste, args.taste_voltage, args.return_swap, args.taste_baseline, args.balance, args.release_probe, args.recurrent_probe, args.pam_probe, args.apl_probe, args.relay_probe, args.bilateral_probe, args.subtype, args.subtype_replication, args.pair_cut, args.subsets, args.subtype_live, args.symmetric_sniff, args.reference_control, args.proxy_control, args.repeat_proxy, args.second_reversal, args.memory_control, args.hidden_omission, args.fresh_events, args.correct_sign, args.two_spike_events, args.relay_voltage, args.relay_timing, args.pam_events, args.contact_noise, args.before_events, args.odour_drive, args.terminal_cut, args.boundary_voltage,args.relay_gain,args.dpm_voltage,args.transfer_events,args.absence_events,args.dose_events,args.matched_relays,args.restricted_targets,args.complementary_targets,args.independent_targets,args.freeze_leader,args.freeze_peer,args.first_update,args.pair_only,args.pair_live)
