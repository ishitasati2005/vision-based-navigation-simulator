"""Procedural curved track geometry and drawing helpers."""

from __future__ import annotations

import math

import pygame

from config import HEIGHT, TRACK_COLOR, TRACK_EDGE_COLOR, TRACK_WIDTH, WIDTH


class Track:
    """A ribbon track defined by a smooth centerline."""

    def center_x(self, y: float) -> float:
        # Gentle S-shaped curve, intentionally deterministic.
        return WIDTH * 0.5 + 105.0 * math.sin((HEIGHT - y) / 185.0)

    def draw(self, surface: pygame.Surface) -> None:
        ys = list(range(-80, HEIGHT + 100, 8))
        centers = [(self.center_x(y), y) for y in ys]
        half = TRACK_WIDTH / 2

        left = []
        right = []
        for x, y in centers:
            # Approximate local normal from the centerline derivative.
            slope = -(105.0 / 185.0) * math.cos((HEIGHT - y) / 185.0)
            norm = math.sqrt(1.0 + slope * slope)
            nx, ny = 1.0 / norm, -slope / norm
            left.append((x - nx * half, y - ny * half))
            right.append((x + nx * half, y + ny * half))

        pygame.draw.polygon(surface, TRACK_EDGE_COLOR, left + right[::-1])
        pygame.draw.polygon(surface, TRACK_COLOR, left[3:-3] + right[::-1][3:-3])

        # Dashed centerline for visual guidance; perception uses the track surface.
        for index in range(0, len(centers) - 1, 8):
            pygame.draw.line(surface, (150, 155, 150),
                             centers[index], centers[min(index + 3, len(centers) - 1)], 3)
