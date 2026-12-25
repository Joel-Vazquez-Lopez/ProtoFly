"""Build Brian2 networks from FlyWire connectome data."""

import pandas as pd
from brian2 import NeuronGroup, Synapses, mV

from protofly.neural.lif import (
    DEFAULT_PARAMS,
    EQUATIONS,
    EQUATIONS_ADAPT,
    THRESHOLD,
    RESET,
    RESET_ADAPT,
)


NT_SIGN = {
    "ACH": 1,
    "GABA": -1,
    "GLUT": -1,
    "DA": 1,
    "SER": 1,
    "OCT": 1,
}

def build_flywire_network(neuron_ids, neurons_df, connections_df,preserve_synaptic_drive=False,
                          nt_fill_from_connections=False, nt_fill_series=None, adaptation_tau=None,):
    """Build a connectome-constrained Brian2 network."""

    # Stable ordering makes runs easier to reproduce.
    neuron_ids = sorted(neuron_ids)

    index = {
        root_id: i
        for i, root_id in enumerate(neuron_ids)
    }

    # --------------------------------------------------
    # Select all FlyWire connections inside the circuit
    # --------------------------------------------------

    circuit = connections_df[
        connections_df["pre_root_id"].isin(index)
        & connections_df["post_root_id"].isin(index)
    ].copy()

    # Combine neuropil-specific rows for the same pair.
    circuit = (
        circuit
        .groupby(
            ["pre_root_id", "post_root_id"],
            as_index=False,
            sort=False,
        )["syn_count"]
        .sum()
    )

    # --------------------------------------------------
    # Map FlyWire IDs -> Brian2 integer indices
    # --------------------------------------------------

    circuit["pre_index"] = (
        circuit["pre_root_id"]
        .map(index)
        .astype("int32")
    )

    circuit["post_index"] = (
        circuit["post_root_id"]
        .map(index)
        .astype("int32")
    )

    # --------------------------------------------------
    # Neurotransmitter sign of presynaptic neuron
    # --------------------------------------------------

    nt_lookup = (
        neurons_df
        .set_index("root_id")["nt_type"]
    )

    if nt_fill_from_connections:
        # Experiment 32 (diagnostic): neurons without a neuron-level label in neurons.csv get the
        # label that connections_princeton.csv gives their outgoing rows (one label per neuron there).
        conn_nt = (
            connections_df.dropna(subset=["nt_type"])
            .groupby("pre_root_id")["nt_type"]
            .first()  # checked 25 Dec 2026: every neuron has a single label across its rows
        )
        nt_lookup = nt_lookup.fillna(conn_nt.reindex(nt_lookup.index))

    if nt_fill_series is not None:
        # Experiment 32 condition C: fill unlabelled neurons from a given root_id -> NT series
        # (Schlegel et al. top_nt, mapped to ACH/GABA/GLUT/DA/SER/OCT).
        nt_lookup = nt_lookup.fillna(nt_fill_series.reindex(nt_lookup.index))

    circuit["nt_type"] = (
        circuit["pre_root_id"]
        .map(nt_lookup)
    )

    circuit["sign"] = (
        circuit["nt_type"]
        .map(NT_SIGN)
        .fillna(0)
        .astype("int8")
    )

    # --------------------------------------------------
    # Create neurons
    # --------------------------------------------------

    if adaptation_tau is None:
        model, reset, namespace = EQUATIONS, ("v = v_rst" if preserve_synaptic_drive else RESET), DEFAULT_PARAMS
    else:  # experiment 38: adaptation available, d_a = 0 everywhere until an experiment sets it
        assert not preserve_synaptic_drive
        model, reset, namespace = EQUATIONS_ADAPT, RESET_ADAPT, dict(DEFAULT_PARAMS, tau_a=adaptation_tau)

    group = NeuronGroup(
        len(neuron_ids),
        model=model,
        threshold=THRESHOLD,
        reset=reset,
        refractory="rfc",
        method="linear",
        namespace=namespace,
    )

    group.v = DEFAULT_PARAMS["v_0"]
    group.g = 0 * mV
    group.rfc = DEFAULT_PARAMS["t_rfc"]

    # --------------------------------------------------
    # Create synapses
    # --------------------------------------------------

    synapses = Synapses(
        group,
        group,
        model="w : volt",
        on_pre="g += w",
        delay=DEFAULT_PARAMS["t_dly"],
    )

    synapses.connect(
        i=circuit["pre_index"].to_numpy(),
        j=circuit["post_index"].to_numpy(),
    )

    weights = (
        circuit["sign"].to_numpy()
        * circuit["syn_count"].to_numpy()
    )

    synapses.w = weights * DEFAULT_PARAMS["w_syn"]

    return group, synapses, index, circuit