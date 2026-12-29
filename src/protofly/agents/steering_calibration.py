"""Experimental A20 motor readout. Call once per 50 ms, with one instance per fly."""
from dataclasses import dataclass
from math import isfinite


@dataclass
class SteeringCalibration:
    """Track recent bilateral imbalance and attenuate correction with pooled sensory activity."""
    baseline: float = 0.0

    def _update(self, quiet, difference, target):
        self.baseline += quiet * (difference - self.baseline) / 10.0

    def step(self, left: int, right: int, antennal_events_per_cell: float) -> float:
        if not all(isfinite(x) and x >= 0 for x in (left, right, antennal_events_per_cell)):
            raise ValueError("Expected finite nonnegative spike counts and sensory activity")
        quiet = 1.0 / (1.0 + antennal_events_per_cell / 0.1)
        difference = float(left) - float(right)
        target = 0.4 * (difference - quiet * self.baseline)
        target = max(-1.0, min(1.0, target)) if left or right else 0.0
        self._update(quiet, difference, target)
        return target


class FeedbackCalibration(SteeringCalibration):
    """A24 variant with feedback from the bounded turn command."""

    def _update(self, quiet, difference, target):
        self.baseline = quiet * (self.baseline + 1.75 * target)
