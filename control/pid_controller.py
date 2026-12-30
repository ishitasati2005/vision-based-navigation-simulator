"""Discrete PID controller with derivative filtering and anti-windup."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class PIDController:
    kp: float
    ki: float = 0.0
    kd: float = 0.0
    output_min: float = -1.0
    output_max: float = 1.0
    integral_limit: float = 1000.0
    derivative_alpha: float = 1.0

    def __post_init__(self):
        if self.output_min >= self.output_max:
            raise ValueError("output_min must be less than output_max")
        if not 0.0 < self.derivative_alpha <= 1.0:
            raise ValueError("derivative_alpha must be in (0, 1]")
        self.reset()

    def reset(self):
        self.integral = 0.0
        self.previous_error = None
        self.filtered_derivative = 0.0

    def update(self, error: float, dt: float) -> float:
        if dt <= 0.0:
            raise ValueError("dt must be positive")

        derivative = 0.0
        if self.previous_error is not None:
            raw_derivative = (error - self.previous_error) / dt
            alpha = self.derivative_alpha
            self.filtered_derivative = (
                alpha * raw_derivative
                + (1.0 - alpha) * self.filtered_derivative
            )
            derivative = self.filtered_derivative

        candidate_integral = max(
            -self.integral_limit,
            min(self.integral_limit, self.integral + error * dt),
        )
        raw_output = (
            self.kp * error
            + self.ki * candidate_integral
            + self.kd * derivative
        )
        output = max(self.output_min, min(self.output_max, raw_output))

        # Conditional integration: do not wind further into saturation.
        saturated_high = raw_output > self.output_max and error > 0
        saturated_low = raw_output < self.output_min and error < 0
        if not (saturated_high or saturated_low):
            self.integral = candidate_integral

        self.previous_error = error
        return output
