"""Entry point for the vision-based navigation simulator."""

import math
import sys

import pygame

from config import FPS, HEIGHT, TEXT_COLOR, WIDTH
from simulation.environment import SimulationEnvironment
from simulation.robot import Robot


def draw_hud(screen: pygame.Surface, robot: Robot, fps: float, lateral_error):
    font = pygame.font.SysFont("consolas", 18)
    lines = [
        "W/UP accelerate  S/DOWN brake  A/LEFT  D/RIGHT steer",
        "R reset   ESC quit",
        f"Speed: {robot.speed:5.1f} px/s   Heading: {math.degrees(robot.heading):6.1f} deg",
        f"Frame rate: {fps:5.1f}",
        f"Vision lateral error: {lateral_error:+.1f} px" if lateral_error is not None
        else "Vision lateral error: unavailable",
        "MODE: MANUAL (autonomous controller is not connected yet)",
    ]
    y = 12
    for line in lines:
        surface = font.render(line, True, TEXT_COLOR)
        screen.blit(surface, (14, y))
        y += 25


def main() -> int:
    pygame.init()
    pygame.display.set_caption("Vision-Based Autonomous Navigation Simulator")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    robot = Robot()
    environment = SimulationEnvironment()
    running = True

    while running:
        dt = min(clock.tick(FPS) / 1000.0, 0.05)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    robot.reset()

        keys = pygame.key.get_pressed()
        throttle = float(keys[pygame.K_w] or keys[pygame.K_UP])
        brake = float(keys[pygame.K_s] or keys[pygame.K_DOWN])
        steering = float(keys[pygame.K_d] or keys[pygame.K_RIGHT]) - float(
            keys[pygame.K_a] or keys[pygame.K_LEFT]
        )

        robot.update_manual(throttle=throttle, brake=brake,
                            steering_input=steering, dt=dt)

        frame = environment.render(screen, robot)
        observation = environment.observe(frame, robot)
        draw_hud(screen, robot, clock.get_fps(), observation.lateral_error)
        pygame.display.flip()

    pygame.quit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
