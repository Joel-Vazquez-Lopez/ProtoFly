"""Continuous intact-brain baseline with no odour, taste, reward or targets."""
import argparse
import csv
from pathlib import Path

import numpy as np

FIELDS = ("step brain_s body_s rate pulses spikes active bpn dng_l dng_r dna_l dna_r "
          "mn9_l mn9_r walking target turn x y z yaw up").split()


def run(condition):
    import pandas as pd
    from brian2 import Hz, ms, seed, Network, PoissonGroup, SpikeMonitor, Synapses, network_operation
    from flygym.anatomy import BodySegment
    from flygym.compose import ActuatorType
    from protofly.agents.nmf_gait import build_sim, Gait, _yaw
    from protofly.connectome.known_neurons import (
        BOLT_PROTOCEREBRAL_NEURONS, STEERING_DESCENDING_NEURONS,
        FORWARD_LOCOMOTION_DESCENDING_NEURONS, FEEDING_MOTOR_NEURONS)
    from protofly.connectome.network import build_flywire_network
    from protofly.neural.lif import DEFAULT_PARAMS

    run_seed = 620102 if condition=='repeat' else 620101
    seed(run_seed)
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    neurons,syn,index,circuit = build_flywire_network(nd.root_id.tolist(),nd,cd)
    print("neurons",len(index),"synapses",len(syn),flush=True)
    del nd,cd,circuit
    sides = ["left","right"]
    motor = [index[group[side]] for group in (FORWARD_LOCOMOTION_DESCENDING_NEURONS["DNg100"],
             STEERING_DESCENDING_NEURONS["DNa02"],FEEDING_MOTOR_NEURONS["MN9"]) for side in sides]
    bpn = [index[r] for group in BOLT_PROTOCEREBRAL_NEURONS.values()
           for side in sides for r in group[side] if r in index]
    assert len(set(bpn))==len(bpn)>0
    rates = np.full(1200,50 if condition=="on" else 0)
    if condition in ('withdraw','repeat'):
        rates[:100] = 50
    stim = PoissonGroup(len(bpn),rates=rates[0]*Hz)
    links = Synapses(stim,neurons,model="strength : volt",on_pre="v_post += strength")
    links.connect(i=np.arange(len(bpn)),j=bpn)
    links.strength = DEFAULT_PARAMS["w_syn"]*250
    monitor = SpikeMonitor(neurons,record=False)
    pulses = SpikeMonitor(stim,record=False)
    sim,fly,pose = build_sim()
    th = fly.get_bodysegs_order().index(BodySegment("c_thorax"))
    gait = Gait(fly,pose,np.load("results/exp42c_best.npy"))
    sim.reset()
    sim.warmup()
    start = sim.time
    dt = sim.timestep
    steps = round(.05/dt)
    assert np.isclose(steps*dt,.05)
    walking = False
    low = 0
    turn = 0.
    prev = np.zeros(len(index),dtype=int)
    last = 0
    completed = 0

    def state():
        xyz = sim.get_body_positions(fly.name)[th]
        _,qx,qy,_ = sim.get_body_rotations(fly.name)[th]
        return [*xyz,_yaw(sim,fly,th),1-2*(qx*qx+qy*qy)]

    def advance(k,time):
        nonlocal prev,last,walking,low,turn,completed
        assert k==completed+1 and abs(time-k*.05)<1e-8
        now = np.asarray(monitor.count[:],dtype=int)
        count = now-prev
        prev = now.copy()
        inputs = int(pulses.num_spikes)
        reads = count[motor]
        forward = reads[:2].sum()
        low = low+1 if forward<2 else 0
        walking = bool((walking and low<2) or forward>=4)
        target = float(np.clip(.4*(reads[2]-reads[3]),-1,1))
        for _ in range(steps):
            turn += (target-turn)*dt/.1
            if not walking and gait.tau==0:
                angles,feet = gait.neutral,np.ones(6)
            else:
                angles,feet = gait.action_step(dt,drive=float(walking),turn=turn)
            sim.set_actuator_inputs(fly.name,ActuatorType.POSITION,angles)
            sim.set_leg_adhesion_states(fly.name,feet)
            sim.step()
        writer.writerow([k,time,sim.time-start,rates[k-1],inputs-last,count.sum(),
                         np.count_nonzero(count),count[bpn].sum(),*reads,int(walking),target,turn,*state()])
        completed = k
        last = inputs
        if k%100==0 or k==1:
            stream.flush()
            print(k,"windows",int(now.sum()),"spikes",flush=True)

    @network_operation(dt=50*ms,when="start")
    def couple(t):
        k = round(float(t/ms)/50)
        if k:
            advance(k,float(t/ms)/1000)
        if k<len(rates) and rates[k]!=rates[k-1]:
            stim.rates = rates[k]*Hz

    net = Network(neurons,syn,stim,links,monitor,pulses,couple)
    dest = Path(f"results/phase2_{condition}.csv")
    temp = dest.with_suffix(".partial.csv")
    with temp.open("w",newline="") as stream:
        writer = csv.writer(stream,lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerow([0]*17+state())
        net.run(60000*ms,namespace={})
        advance(1200,float(net.t/ms)/1000)
    assert np.isclose(sim.time-start,60) and completed==1200
    np.savez_compressed(dest.with_suffix(".npz"),counts=prev,roots=np.array(sorted(index)),
                        bpn=bpn,motor=motor,dt=dt,seed=run_seed)
    temp.replace(dest)


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("condition",choices=["off","on","withdraw","repeat"])
    run(parser.parse_args().condition)
