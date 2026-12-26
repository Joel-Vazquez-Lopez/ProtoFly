"""49p. Run from root with PYTHONPATH=src python experiments/05_learning/49p_broad.py."""
from importlib import import_module

import numpy as np
from brian2 import Hz, PoissonGroup, Synapses, ms
from protofly.connectome.known_neurons import antennal_orco_root_ids


def main():
    lateral = import_module("49o_lateral")
    brain = import_module("49l_replay")
    orco = antennal_orco_root_ids(brain.ann, substrate_root_ids=brain.index)
    targets = [brain.index[r] for side in ("left", "right") for r in orco[side]]
    print("Broad population", {k: len(v) for k, v in orco.items()}, flush=True)
    broad = PoissonGroup(len(targets), rates=0 * Hz)
    links = Synapses(broad, brain.neurons, model="w : volt", on_pre="v_post += w")
    links.connect(i=np.arange(len(targets)), j=targets)
    links.w = brain.DEFAULT_PARAMS["w_syn"] * 250
    brain.neurons.rfc[targets] = 0 * ms
    brain.net.add(broad, links)
    brain.glom["broad"] = targets
    brain.pgs["broad"] = broad
    lateral.run("broad")
    with np.load("results/exp49o_broad.npz") as rec:
        lateral.report("broad", rec["windows"])


if __name__ == "__main__":
    main()
