"""Small reusable metrics for path-tracking experiments."""

from __future__ import annotations

import math


class TrackingMetrics:
    def __init__(self):
        self.errors: list[float] = []

    def add_error(self, error: float | None) -> None:
        if error is not None and math.isfinite(error):
            self.errors.append(float(error))

    @property
    def mean_absolute_error(self) -> float | None:
        if not self.errors:
            return None
        return sum(abs(value) for value in self.errors) / len(self.errors)

    @property
    def root_mean_square_error(self) -> float | None:
        if not self.errors:
            return None
        return math.sqrt(sum(value * value for value in self.errors) / len(self.errors))
