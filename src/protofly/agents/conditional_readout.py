"""Optional supervised 49zh readout. Does not change the default steering circuit."""
import csv
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Decision:
    side_score: float
    match_score: float

    def turn_target(self, *, blind=False):
        """49zi gait convention, positive left. Apply only after sampling."""
        gain = .8 if self.match_score > 0 and not blind else .2
        return gain if self.side_score > 0 else -gain


class ConditionalReadout:
    """Map one 900 ms sample to scores using a frozen, root-ID aligned CSV."""

    def __init__(self, path, root_to_index, *, branch):
        if branch not in ("descending", "direct", "mixed"):
            raise ValueError("Choose descending, direct or mixed")
        with open(path, newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.models = []
        for model in ("side", branch):
            selected = [r for r in rows if r["model"] == model]
            ids = [root_to_index[int(r["root"])] for r in selected]
            if not ids or min(ids) < 0 or len(set(ids)) != len(ids):
                raise ValueError(f"Invalid neuron mapping for {model}")
            center = np.array([float(r["center"]) for r in selected])
            beta = np.array([float(r["beta"]) for r in selected])
            if not np.isfinite([center, beta]).all():
                raise ValueError("Invalid coefficients")
            self.models.append((np.asarray(ids), center, beta))

    def observe(self, counts):
        """Use spike counts from 100 ms through the end of the 1 s trial."""
        x = np.asarray(counts)
        if x.ndim != 1 or not np.isfinite(x).all() or (x < 0).any():
            raise ValueError("Expected one finite nonnegative count vector")
        return Decision(*(float((x[i]-center) @ beta) for i, center, beta in self.models))
