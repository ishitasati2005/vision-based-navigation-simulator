"""Translate vision observations into signed path-tracking error."""

from dataclasses import dataclass


@dataclass
class NavigationState:
    path_visible: bool
    lateral_error: float | None
    confidence: float


class NavigationManager:
    def update(self, observation) -> NavigationState:
        error = observation.lateral_error
        return NavigationState(
            path_visible=error is not None,
            lateral_error=error,
            confidence=observation.confidence,
        )
