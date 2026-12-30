"""Track segmentation and look-ahead center estimation."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from vision.preprocessing import bright_surface_mask


@dataclass
class PathObservation:
    mask: np.ndarray
    center_x: float | None
    confidence: float


class PathDetector:
    def __init__(self, lookahead_fraction: float = 0.72,
                 min_pixels: int = 30):
        if not 0.0 < lookahead_fraction < 1.0:
            raise ValueError("lookahead_fraction must be between 0 and 1")
        self.lookahead_fraction = lookahead_fraction
        self.min_pixels = min_pixels

    def detect(self, frame: np.ndarray) -> PathObservation:
        mask = bright_surface_mask(frame)
        row = int(mask.shape[0] * self.lookahead_fraction)
        band = mask[max(0, row - 3):min(mask.shape[0], row + 4), :]
        xs = np.where(band > 0)[1]

        if len(xs) < self.min_pixels:
            return PathObservation(mask=mask, center_x=None, confidence=0.0)

        center = float(np.mean(xs))
        confidence = min(1.0, len(xs) / (mask.shape[0] * 0.15))
        return PathObservation(mask=mask, center_x=center, confidence=confidence)
