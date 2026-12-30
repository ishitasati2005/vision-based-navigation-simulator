"""Pygame world rendering and virtual camera observation."""

from __future__ import annotations

from dataclasses import dataclass

import cv2
import numpy as np
import pygame

from config import (
    BACKGROUND, CAMERA_FORWARD_OFFSET, CAMERA_HEIGHT, CAMERA_WIDTH,
    HEIGHT, ROBOT_COLOR, WIDTH,
)
from simulation.track import Track
from vision.path_detection import PathDetector, PathObservation


@dataclass
class CameraObservation:
    frame: np.ndarray
    mask: np.ndarray
    lateral_error: float | None
    path_center_x: float | None


class SimulationEnvironment:
    def __init__(self):
        self.track = Track()
        self.detector = PathDetector()

    def render(self, screen: pygame.Surface, robot) -> np.ndarray:
        screen.fill(BACKGROUND)
        self.track.draw(screen)

        # Robot body is a small oriented rectangle.
        body = pygame.Surface((30, 48), pygame.SRCALPHA)
        pygame.draw.rect(body, ROBOT_COLOR, (0, 0, 30, 48), border_radius=6)
        pygame.draw.polygon(body, (245, 245, 255), [(15, 4), (8, 15), (22, 15)])
        rotated = pygame.transform.rotate(body, -np.degrees(robot.heading) - 90)
        rect = rotated.get_rect(center=(round(robot.x), round(robot.y)))
        screen.blit(rotated, rect)

        # pygame surfarray uses (width, height, channels); OpenCV expects (height, width, channels).
        pygame.display.flip()
        return np.transpose(pygame.surfarray.array3d(screen), (1, 0, 2)).copy()

    def observe(self, frame: np.ndarray, robot) -> CameraObservation:
        """Crop a forward view and estimate path center from image pixels."""
        height, width = frame.shape[:2]
        cx, cy = int(robot.x), int(robot.y - CAMERA_FORWARD_OFFSET - CAMERA_HEIGHT // 2)
        x1 = max(0, min(width - CAMERA_WIDTH, cx - CAMERA_WIDTH // 2))
        y1 = max(0, min(height - CAMERA_HEIGHT, cy - CAMERA_HEIGHT // 2))
        camera = frame[y1:y1 + CAMERA_HEIGHT, x1:x1 + CAMERA_WIDTH]
        result: PathObservation = self.detector.detect(camera)

        # Path center is measured in camera pixels; robot's projected center is camera center.
        error = None
        if result.center_x is not None:
            error = result.center_x - camera.shape[1] / 2

        return CameraObservation(
            frame=camera,
            mask=result.mask,
            lateral_error=error,
            path_center_x=result.center_x,
        )
