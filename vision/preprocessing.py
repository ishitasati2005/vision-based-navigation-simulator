"""Image preprocessing helpers."""

import cv2
import numpy as np


def bright_surface_mask(frame: np.ndarray) -> np.ndarray:
    """Segment the light-colored track from the darker world background."""
    if frame is None or frame.size == 0:
        raise ValueError("frame must be a non-empty image")

    hsv = cv2.cvtColor(frame, cv2.COLOR_RGB2HSV)
    lower = np.array([0, 0, 145], dtype=np.uint8)
    upper = np.array([180, 75, 255], dtype=np.uint8)
    mask = cv2.inRange(hsv, lower, upper)

    kernel = np.ones((5, 5), dtype=np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    return mask
