"""Kinematic robot model using the bicycle approximation."""

from __future__ import annotations

import math

from config import ROBOT_START, ROBOT_START_HEADING


def clamp(value: float, lower: float, upper: float) -> float:
    return max(lower, min(upper, value))


class Robot:
    def __init__(self, x: float = ROBOT_START[0], y: float = ROBOT_START[1],
                 heading: float = ROBOT_START_HEADING):
        self.start = (float(x), float(y), float(heading))
        self.x = float(x)
        self.y = float(y)
        self.heading = float(heading)
        self.speed = 0.0
        self.max_speed = 190.0
        self.max_acceleration = 135.0
        self.brake_acceleration = 240.0
        self.wheelbase = 54.0
        self.max_steering_angle = math.radians(32.0)

    def reset(self) -> None:
        self.x, self.y, self.heading = self.start
        self.speed = 0.0

    def update(self, steering_angle: float, throttle: float, brake: float,
               dt: float) -> None:
        """Advance the vehicle state; angles are in radians, dt in seconds."""
        if dt <= 0:
            return

        steering_angle = clamp(
            steering_angle, -self.max_steering_angle, self.max_steering_angle
        )
        throttle = clamp(throttle, 0.0, 1.0)
        brake = clamp(brake, 0.0, 1.0)

        self.speed += (
            throttle * self.max_acceleration
            - brake * self.brake_acceleration
        ) * dt
        self.speed = clamp(self.speed, 0.0, self.max_speed)

        # Screen coordinates have positive y downward. Heading -pi/2 faces up.
        self.x += self.speed * math.cos(self.heading) * dt
        self.y += self.speed * math.sin(self.heading) * dt
        self.heading += (
            self.speed / self.wheelbase
        ) * math.tan(steering_angle) * dt
        self.heading = (self.heading + math.pi) % (2 * math.pi) - math.pi

    def update_manual(self, throttle: float, brake: float,
                      steering_input: float, dt: float) -> None:
        angle = clamp(steering_input, -1.0, 1.0) * self.max_steering_angle
        self.update(angle, throttle, brake, dt)
